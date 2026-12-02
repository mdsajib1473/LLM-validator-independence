import json
import os
import re
import socket
import subprocess
import time
import urllib.request

from models import MODELS, blob_path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LLAMA_SERVER = os.path.join(ROOT, "tools", "llama.cpp-b12835-cuda13.5", "llama-server.exe")
OLLAMA_EXE = r"C:\Users\ADMIN\AppData\Local\Programs\Ollama\ollama.exe"
OLLAMA_MODELS = r"C:\Users\ADMIN\.ollama\models"
LOG_DIR = os.path.join(ROOT, "results", "server_logs")
WARMUP_PROMPT = "Hi"


def load_settings():
    with open(os.path.join(ROOT, "config", "runtime_settings.json"), encoding="utf8") as f:
        return json.load(f)


def http(url, body=None, timeout=600, method=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    return json.loads(raw) if raw else {}


def port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        return sock.connect_ex(("127.0.0.1", port)) == 0


def kill_tree(proc):
    if proc is None or proc.poll() is not None:
        return
    subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    try:
        proc.wait(30)
    except subprocess.TimeoutExpired:
        proc.kill()


def child_cmdlines(pid, name):
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='%s' AND ParentProcessId=%d\" | "
          "ForEach-Object { $_.CommandLine }") % (name, pid)
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True).stdout
    return [l.strip() for l in out.splitlines() if l.strip()]


def gpu_process_memory(pid):
    ps = ("$o=@{}; foreach($c in 'Dedicated Usage','Shared Usage'){ $o[$c]=[int64](((Get-Counter \"\\GPU Process Memory(pid_%d_*)\\$c\" "
          "-ErrorAction SilentlyContinue).CounterSamples | Measure-Object CookedValue -Sum).Sum) }; $o | ConvertTo-Json -Compress") % pid
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True).stdout.strip()
    try:
        d = json.loads(out)
        return {"dedicated_mib": round(d["Dedicated Usage"] / 2 ** 20), "shared_mib": round(d["Shared Usage"] / 2 ** 20)}
    except Exception:
        return {"dedicated_mib": None, "shared_mib": None}


def child_pids(pid, name):
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='%s' AND ParentProcessId=%d\" | "
          "ForEach-Object { $_.ProcessId }") % (name, pid)
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True).stdout
    return [int(x) for x in out.split()]


BUF_RE = re.compile(r"(\w+?)\s+(model|KV|compute|output|RS) buffer size =\s+([\d.]+) MiB")
OFF_RE = re.compile(r"offloaded (\d+)/(\d+) layers to GPU")


def parse_load_log(path):
    with open(path, encoding="utf8", errors="replace") as f:
        text = f.read()
    bufs = {}
    for dev, kind, mib in BUF_RE.findall(text):
        k = dev + "_" + kind
        bufs[k] = round(bufs.get(k, 0.0) + float(mib), 2)
    off = OFF_RE.findall(text)
    gpu_total = round(sum(v for k, v in bufs.items() if k.startswith("CUDA0")), 1)
    return {"layers_offloaded": "%s/%s" % off[-1] if off else None, "buffers_mib": bufs,
            "cuda0_required_mib": gpu_total,
            "host_model_buffer_mib": round(sum(v for k, v in bufs.items() if k.endswith("_model") and not k.startswith("CUDA0")), 1)}


def fit_report(path, mem):
    info = parse_load_log(path)
    ded = mem.get("dedicated_mib")
    info.update(mem)
    info["spill_suspected"] = bool(ded is not None and info["cuda0_required_mib"] and ded + 64 < info["cuda0_required_mib"])
    return info


def wait_ready(check, proc, timeout):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if proc.poll() is not None:
            raise RuntimeError("server exited with code %s" % proc.returncode)
        try:
            if check():
                return time.time() - t0
        except Exception:
            pass
        time.sleep(0.5)
    raise RuntimeError("server not ready after %ss" % timeout)


def cache_mode(settings, runtime, mode):
    m = settings["cache_modes"][mode][runtime]
    if m is None:
        raise ValueError("cache mode %s is not available on %s" % (mode, runtime))
    return m


class LlamaServer:
    name = "llamacpp"

    def __init__(self, model_key, settings, concurrency, cache, tag, hardware="gpu", ctx_per_slot=None):
        self.model_key = model_key
        self.s = settings
        self.np = concurrency
        self.ctx = ctx_per_slot or settings["ctx_per_slot"][str(concurrency)]
        self.cache = cache
        self.hardware = hardware
        self.ngl = settings["n_gpu_layers"] if hardware == "gpu" else 0
        self.cm = cache_mode(settings, "llamacpp", cache)
        self.port = settings["llamacpp"]["port"]
        self.base = "http://127.0.0.1:%d" % self.port
        self.tag = tag
        self.proc = None
        self.args = None

    def start(self):
        if port_in_use(self.port):
            raise RuntimeError("port %d already in use" % self.port)
        s = self.s
        ctx_total = self.ctx * self.np
        self.args = [
            LLAMA_SERVER, "-m", blob_path(self.model_key),
            "-c", str(ctx_total), "-np", str(self.np),
            "-ngl", str(self.ngl), "-fa", s["flash_attn"],
            "-b", str(s["batch"]), "-ub", str(s["ubatch"]),
            "-t", str(s["threads"]), "-tb", str(s["threads"]),
            "-ctk", s["kv_cache_type"], "-ctv", s["kv_cache_type"],
            "--host", "127.0.0.1", "--port", str(self.port),
            "--no-webui", "--no-jinja", "--chat-template", "chatml",
            "--seed", str(s["seed"]), "--metrics", "--slots",
            "--fit", s["fit"], "--context-shift", "--keep", str(s["keep"]),
            "--cache-ram", str(self.cm["cache_ram_mib"]), "--cache-reuse", str(self.cm["cache_reuse"]),
            "--no-kv-unified", "--load-mode", s["load_mode"], "--log-verbosity", str(s["log_verbosity"]),
        ]
        os.makedirs(LOG_DIR, exist_ok=True)
        self.log_path = os.path.join(LOG_DIR, "llamacpp_%s_%s.log" % (self.model_key, self.tag))
        self.log = open(self.log_path, "w", encoding="utf8")
        env = dict(os.environ)
        if self.hardware == "cpu":
            env["CUDA_VISIBLE_DEVICES"] = "-1"
        self.proc = subprocess.Popen(self.args, stdout=self.log, stderr=subprocess.STDOUT, env=env)
        self.ready_s = wait_ready(lambda: http(self.base + "/health", timeout=5).get("status") == "ok", self.proc, 300)
        self.build = http(self.base + "/props").get("build_info")
        self.warmup()
        return self

    def warmup(self):
        for slot in range(self.np):
            self.complete(WARMUP_PROMPT, 1)

    def stop(self):
        kill_tree(self.proc)
        if self.proc:
            self.log.close()
        time.sleep(2)

    def tokenize(self, prompt, add_special=True):
        return http(self.base + "/tokenize", {"content": prompt, "add_special": add_special, "with_pieces": True})["tokens"]

    def complete(self, prompt, max_tokens):
        s = self.s
        body = {
            "prompt": prompt, "n_predict": max_tokens, "temperature": 0.0, "top_k": 1, "seed": s["seed"],
            "cache_prompt": self.cm["cache_prompt"], "n_probs": s["top_logprobs"], "post_sampling_probs": False,
            "return_tokens": True, "stream": False,
        }
        t0 = time.perf_counter()
        r = http(self.base + "/completion", body)
        lat = time.perf_counter() - t0
        tim = r.get("timings", {})
        probs = r.get("completion_probabilities") or []
        top = None
        if probs:
            top = [{"token": p.get("token"), "logprob": p.get("logprob")} for p in probs[0].get("top_logprobs", [])]
        return {
            "raw_output": r.get("content", ""), "latency_s": lat,
            "prompt_tokens": tim.get("prompt_n", 0) + tim.get("cache_n", 0),
            "prompt_tokens_evaluated": tim.get("prompt_n"),
            "cached_tokens": tim.get("cache_n"), "completion_tokens": tim.get("predicted_n"),
            "top_logprobs_first": top, "stop_type": r.get("stop_type"), "slot_id": r.get("id_slot"),
        }

    def runner_cmdline(self):
        return [" ".join(self.args)]

    def runner_memory(self):
        return gpu_process_memory(self.proc.pid)


class OllamaServer:
    name = "ollama"

    def __init__(self, model_key, settings, concurrency, cache, tag, hardware="gpu", ctx_per_slot=None):
        self.model_key = model_key
        self.s = settings
        self.np = concurrency
        self.ctx = ctx_per_slot or settings["ctx_per_slot"][str(concurrency)]
        self.cache = cache
        self.hardware = hardware
        self.ngl = settings["n_gpu_layers"] if hardware == "gpu" else 0
        self.cm = cache_mode(settings, "ollama", cache)
        self.port = settings["ollama"]["port"]
        self.base = "http://127.0.0.1:%d" % self.port
        self.tag = tag
        self.proc = None
        self.model = MODELS[model_key]["ollama_tag"]

    def env(self):
        e = dict(os.environ)
        s = self.s
        e.update({
            "OLLAMA_HOST": "127.0.0.1:%d" % self.port,
            "OLLAMA_MODELS": OLLAMA_MODELS,
            "OLLAMA_FLASH_ATTENTION": "1" if s["flash_attn"] == "on" else "0",
            "OLLAMA_NUM_PARALLEL": str(self.np),
            "OLLAMA_MAX_LOADED_MODELS": "1",
            "OLLAMA_KV_CACHE_TYPE": s["kv_cache_type"],
            "OLLAMA_KEEP_ALIVE": "60m",
            "OLLAMA_CONTEXT_LENGTH": str(self.ctx),
            "OLLAMA_NOPRUNE": "1",
            "OLLAMA_VULKAN": "0",
            "OLLAMA_NO_CLOUD": "1",
            "OLLAMA_DEBUG": "1",
            "LLAMA_ARG_FIT": s["fit"],
        })
        for k, v in self.cm["env"].items():
            e[k] = str(v)
        if self.hardware == "cpu":
            e["CUDA_VISIBLE_DEVICES"] = "-1"
        return e

    def start(self):
        if port_in_use(self.port):
            raise RuntimeError("port %d already in use" % self.port)
        os.makedirs(LOG_DIR, exist_ok=True)
        self.log_path = os.path.join(LOG_DIR, "ollama_%s_%s.log" % (self.model_key, self.tag))
        self.log = open(self.log_path, "w", encoding="utf8")
        self.proc = subprocess.Popen([OLLAMA_EXE, "serve"], env=self.env(), stdout=self.log, stderr=subprocess.STDOUT)
        wait_ready(lambda: "version" in http(self.base + "/api/version", timeout=5), self.proc, 120)
        self.build = http(self.base + "/api/version")["version"]
        t0 = time.time()
        self.warmup()
        self.ready_s = time.time() - t0
        return self

    def warmup(self):
        for slot in range(self.np):
            self.generate(WARMUP_PROMPT, 1)

    def stop(self):
        try:
            http(self.base + "/api/generate", {"model": self.model, "keep_alive": 0}, timeout=60)
        except Exception:
            pass
        kill_tree(self.proc)
        if self.proc:
            self.log.close()
        time.sleep(3)

    def options(self, max_tokens):
        s = self.s
        return {
            "num_ctx": self.ctx, "num_batch": s["batch"], "num_gpu": self.ngl,
            "num_thread": s["threads"], "temperature": 0.0, "top_k": 1, "seed": s["seed"], "num_predict": max_tokens,
        }

    def generate(self, prompt, max_tokens):
        body = {"model": self.model, "prompt": prompt, "raw": True, "stream": False,
                "options": self.options(max_tokens), "logprobs": True, "top_logprobs": self.s["top_logprobs"]}
        t0 = time.perf_counter()
        r = http(self.base + "/api/generate", body)
        lat = time.perf_counter() - t0
        top = None
        lp = r.get("logprobs") or []
        if lp:
            top = [{"token": p.get("token"), "logprob": p.get("logprob")} for p in lp[0].get("top_logprobs", [])]
        return r, lat, top

    def complete(self, prompt, max_tokens):
        r, lat, top = self.generate(prompt, max_tokens)
        return {
            "raw_output": r.get("response", ""), "latency_s": lat,
            "prompt_tokens": r.get("prompt_eval_count"),
            "prompt_tokens_evaluated": (r.get("prompt_eval_count") or 0) - (r.get("prompt_eval_cached_count") or 0),
            "cached_tokens": r.get("prompt_eval_cached_count"), "completion_tokens": r.get("eval_count"),
            "top_logprobs_first": top, "stop_type": r.get("done_reason"),
            "thinking": r.get("thinking"),
        }

    def runner_cmdline(self):
        return child_cmdlines(self.proc.pid, "llama-server.exe")

    def runner_memory(self):
        pids = child_pids(self.proc.pid, "llama-server.exe")
        if not pids:
            return {"dedicated_mib": None, "shared_mib": None}
        return gpu_process_memory(pids[0])


RUNTIMES = {"llamacpp": LlamaServer, "ollama": OllamaServer}
