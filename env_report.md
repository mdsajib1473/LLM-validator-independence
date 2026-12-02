# BlockSys 2027 environment report

Date: 2026-11-29. Machine checked read only except for model pulls into the Ollama store and one local Ollama tag (see section 6).

## 1. Hardware

| Item | Value |
|---|---|
| GPU | NVIDIA GeForce RTX 3060, 12288 MiB total, 11078 MiB free at idle (about 750 to 1040 MiB used by the desktop) |
| GPU driver | 621.24, CUDA UMD 13.5, WDDM mode, power cap shown as 144 W |
| CUDA toolkit | nvcc 12.6 at C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.6 (not used by Ollama) |
| CPU | AMD Ryzen 7 7700, 8 cores, 16 threads (Ollama loads ggml-cpu-zen4.dll) |
| RAM | 16 GB, one DIMM (AD5U480016G-B, DDR5 4800), so single channel. 15.2 GiB visible, about 3 to 6 GB free during checks |
| OS | Windows 11 Enterprise 10.0.26200 |
| Disk | C: holds C:\Users\ADMIN\.ollama. Free 278.8 GB before pulls, 228.4 GB after |

## 2. Software versions

| Item | Value |
|---|---|
| Ollama | 0.40.2 (client and server). Update 0.40.19 is offered by the app updater |
| Ollama runner | Ollama 0.40.2 serves every model by starting its bundled llama-server: C:\Users\ADMIN\AppData\Local\Programs\Ollama\lib\ollama\llama-server.exe |
| Bundled llama.cpp build | `version: 0.5.0-dev (build 1, commit 631109b34)`, built with Clang 18.1.8 for Windows AMD64. /props reports build_info `b1-631109b34` |
| Backend in use | CUDA 13 (lib\ollama\cuda_v13\ggml-cuda.dll, cublas64_13.dll) plus ggml-cpu-zen4.dll, confirmed from the DLLs loaded by the runner process |
| Runner arguments seen | `-c 8192 -np 1 --no-jinja --chat-template chatml --load-mode none --flash-attn auto -b 1024 -ub 1024 --context-shift --keep 4`. Ollama renders prompts itself, so the chatml template is not what the model sees |
| Ollama server config | OLLAMA_FLASH_ATTENTION false, OLLAMA_VULKAN true, OLLAMA_NUM_PARALLEL 1, OLLAMA_KV_CACHE_TYPE default (f16), OLLAMA_KEEP_ALIVE 5m |
| Standalone llama.cpp | Installed 2026-11-29 in the project folder: tools\llama.cpp-b12835-cuda13.5\llama-server.exe, `version: 1.1.0-dev (build 12835, commit dc8e7ebf5)`, built with Clang 22.1.8, CUDA 13.5 backend, sees `CUDA0: NVIDIA GeForce RTX 3060`. Not on PATH, call it by full path. No LM Studio, WSL or Docker |

## 3. Model choice

Requirement: two or more non Qwen instruct families, 7B to 9B, Q4_K_M and Q8_0 both in GGUF, both fully on GPU at 8k context, best Bangla and English.

| Candidate | Result |
|---|---|
| Llama 3.1 8B Instruct | Chosen. Exact tags exist. Reasonable Bangla |
| Gemma 2 9B Instruct | Rejected. Q8_0 is 9.83 GB, and with an 8k f16 KV cache (about 2 to 2.75 GB) it is estimated not to fit in the 11 GB that is free |
| Gemma 4 E4B (gemma4:e4b-it) | Chosen as the substitute for Gemma 2. Newer Gemma family model, 7.5B total parameters (4.5B effective), Q4_K_M and Q8_0 tags exist, 140+ language pretraining, best Bangla of the set in the smoke test, and Q8_0 fits on the GPU |
| Mistral 7B Instruct v0.3 | Chosen as a third family and fallback. Exact tags exist. Bangla is poor (see section 5) |
| Gemma 4 12B, Ministral 3 8B, Granite 4.2 8B, others | Not chosen. Outside 7B to 9B, or Q8_0 near 9.9 GB, or weak Bangla evidence |

The user approved the full set (41.15 GB) plus qwen2.5:7b-instruct-q8_0 (8.10 GB), because every preferred pair was over the 25 GB auto pull limit. Total pulled 49.24 GB.

## 4. Models

Measured with Ollama 0.40.2, num_ctx 8192, temperature 0, seed 42, num_predict 256, English prompt of about 30 tokens, 3 timed runs after one warm up run. VRAM used is nvidia-smi memory.used after the runs minus the idle baseline before loading (748 MiB, 758 MiB and 728 MiB for the two Mistral rows), so it includes weights, KV cache and compute buffers. Q4 and Q8 are counted as Q4_K_M and Q8_0 as written in the GGUF general.file_type field (15 and 7).

| Tag | Family | Parameters | Quantization | File size (model blob) | VRAM used at 8k | Fits fully on GPU | Decode tok/s | Prompt tok/s |
|---|---|---|---|---|---|---|---|---|
| qwen2.5:7b (same blob as qwen2.5-7b-8k) | Qwen2.5 | 7.62B | Q4_K_M | 4.68 GB | 5012 MiB | yes | 67.6 | 223 |
| qwen2.5:7b-instruct-q8_0 | Qwen2.5 | 7.62B | Q8_0 | 8.10 GB | 8008 MiB | yes | 42.4 | 299 |
| qwen2.5:14b (same blob as qwen2.5-14b-8k) | Qwen2.5 | 14.77B | Q4_K_M | 8.99 GB | 9922 MiB | yes | 35.1 | 195 |
| llama3.1:8b-instruct-q4_K_M | Llama 3.1 | 8.03B | Q4_K_M | 4.92 GB | 5774 MiB | yes | 64.4 | 167 |
| llama3.1:8b-instruct-q8_0 | Llama 3.1 | 8.03B | Q8_0 | 8.54 GB | 8860 MiB | yes | 39.8 | 168 |
| gemma4:e4b-it-q4_K_M | Gemma 4 | 7.52B | Q4_K_M (imatrix, see 5.1) | 5.49 GB + 0.99 GB projector + 0.10 GB draft | 4876 MiB | yes | 99.4 with draft | 41 |
| gemma4-e4b-q4-nodraft:test | Gemma 4 | 7.52B | Q4_K_M, same blob, no draft | 5.49 GB + 0.99 GB projector | 4728 MiB | yes | 75.1 | 40 |
| gemma4:e4b-it-q8_0 | Gemma 4 | 7.52B | Q8_0 | 8.03 GB + 0.99 GB projector | 6368 MiB | yes | 56.0 | 42 |
| mistral:7b-instruct-v0.3-q4_K_M | Mistral | 7.25B | Q4_K_M | 4.37 GB | 5463 MiB | yes | 68.0 | 239 |
| mistral:7b-instruct-v0.3-q8_0 | Mistral | 7.25B | Q8_0 | 7.70 GB | 8496 MiB | yes | 41.3 | 120 |

All rows showed `100% GPU` and `CONTEXT 8192` in ollama ps, runner `llamacpp`. Three runs per model gave byte identical text at temperature 0. Prompt tok/s is from one 30 token prompt and is only a rough number.

## 5. Checks requested before benchmarking

### 5.1 Gemma 4 E4B thinking and draft file

Thinking:
- Both tags report thinking levels `false, true`, default `true`.
- `think` omitted or `true`: the model writes a thinking block (859 to 972 characters on a claim check prompt) in message.thinking, and spends 242 to 264 tokens.
- `think: false`: message.thinking is empty, no thinking tags leak into content, 24 tokens. Thinking can be turned off on both Q4 and Q8 through the API `think` field.
- For the study, always send `think: false` explicitly, since the default is on.

Draft file:
- The Q4_K_M tag ships a third GGUF (architecture `gemma4-assistant`, 78M parameters, Q8_0, 98.7 MB) as a DRAFT layer with `draft_num_predict 3`. This is speculative decoding. The Q8_0 tag has no draft layer and no draft_num_predict.
- Test: 4 prompts (English explanation, English claim check, Bangla question, English triage label), think false, temperature 0, seed 42, each run twice, in four setups: Q4 default with draft, Q4 with `draft_num_predict: 0`, Q4 rebuilt without the draft layer (gemma4-e4b-q4-nodraft:test, same model and projector blobs), and Q8.
- Result: all three Q4 setups gave byte identical output on all 4 prompts, and every setup repeated itself exactly. The draft changed only speed (96 and 106 tok/s with draft against 72 to 76 tok/s without on the two English prose prompts).
- Q8 matched Q4 on 3 of 4 prompts and differed on the long English explanation, which is a real quantization effect, not a draft effect.

Same decoding path:
- Without changes, no. Q4 runs speculative decoding with the draft model, Q8 runs plain autoregressive decoding. In this test the greedy output was the same, but the computation path differs (batched verification of draft tokens), so it is not the same path.
- Use `gemma4-e4b-q4-nodraft:test`, or send `draft_num_predict: 0` to `gemma4:e4b-it-q4_K_M`, to get the same path as Q8.
- The two tags also come from different conversion lines. The Q4 manifest layers say `from: gemma4-validation-20260929:e4b-imatrix-attention-q6-q8-draft2`, GGUF name `Source`. The Q8 layers say `from: dhiltgen/gemma4:e4b-it-q8_0-llamacpp`, GGUF name `Source Special`. Their projector blobs differ too. The Q4 file is an imatrix quant with some attention tensors at Q6 and Q8, so it is not a plain Q4_K_M. Mention this in the paper when comparing Gemma Q4 against Q8.

### 5.2 Installed qwen2.5:7b against qwen2.5:7b-instruct-q4_K_M

Same. The local manifest sha256 is 845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e, and the registry serves the identical manifest for `qwen2.5:7b`, `qwen2.5:7b-instruct` and `qwen2.5:7b-instruct-q4_K_M`. Model blob sha256:2bada8a7450677000f678be90653b85d364de7db25eb5ea54136ada5f3933730 in all three. The same holds for qwen2.5:14b and qwen2.5:14b-instruct-q4_K_M (manifest 7cdf5a0187d5..., blob 2049f567...). The two `-8k` tags reuse the same blobs and only add the parameter `{"num_ctx":8192}`. Their outputs were identical to the base tags.

### 5.3 Exact digests and builds

Builds:
- Ollama 0.40.2, C:\Users\ADMIN\AppData\Local\Programs\Ollama\ollama.exe, sha256 prefix 9EAEC399FD941073.
- Bundled llama.cpp: llama-server.exe `0.5.0-dev (build 1, commit 631109b34)`, build_info `b1-631109b34`, sha256 prefix F40A1235A8B0B546. The commit is from Ollama's own llama.cpp build, not an upstream llama.cpp release tag.
- Upstream llama.cpp: b12835 (release 2026-11-28), `version: 1.1.0-dev (build 12835, commit dc8e7ebf5)`. Release zips used, both checked against the GitHub release digests:
  - llama-b12835-bin-win-cuda-13.5-x64.zip, 232730180 bytes, sha256:a3d11930d037523af8c430c6889c701940c3080df8566246dce104a74eea8463
  - cudart-llama-bin-win-cuda-13.5-x64.zip, 426314199 bytes, sha256:c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba

Every GGUF blob was rehashed on disk and matched its digest.

| Tag | Manifest digest (Ollama ID) | Model blob | Other GGUF blobs |
|---|---|---|---|
| llama3.1:8b-instruct-q4_K_M | sha256:46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e | sha256:667b0c1932bc6ffc593ed1d03f895bf2dc8dc6df21db3042284a6f4416b06a29 | none |
| llama3.1:8b-instruct-q8_0 | sha256:b158ded76fa05be6bce8a682099ce5df8c5571340a04cf63a2923464679db576 | sha256:cc04e85e1f866a5ba87dd66b5260f0cb32354e2c66505e86a7ac3c0092272b7d | none |
| gemma4:e4b-it-q4_K_M | sha256:dc35e8d9c6061baa6f0fa870975ab6932e2542b579b13ea0f199fa4bb7300c9c | sha256:370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c | projector sha256:4cb21b935cd7e79daed76f3154e82f2f160ad7a9d8d22cb5f14c7b93d5fb38ba, draft sha256:05612e54110f8f68bade01dfcc546cdc6914d11dde0b650a65f263f0f87bbbd2 |
| gemma4:e4b-it-q8_0 | sha256:3721c8128dc2e6cabed512039c22f63629c0ad6786b0fc852a9e4da47a6953f3 | sha256:38e6c022cc27cf948a903d228c4485bb221f004e7b9a34e6c076f7e7aee22592 | projector sha256:7c52d53abc912c6f672efad69f14454dfd2daeca6aa4568620a8125d4c08b0e0 |
| mistral:7b-instruct-v0.3-q4_K_M | sha256:6577803aa9a036369e481d648a2baebb381ebc6e897f2bb9a766a2aa7bfbc1cf | sha256:f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f | none |
| mistral:7b-instruct-v0.3-q8_0 | sha256:7aae4c4eed1138ce92b028bcd348f9fee635025f6ee2a41792c0fb4b3db55b54 | sha256:6e3f7757a149db5a1acc9d1e8efa55ca5ccb6e0bf402f312369a4eca0ad390a0 | none |
| qwen2.5:7b-instruct-q8_0 | sha256:2d9500c948416525a044cc51a47a1ef93deb045aebf2f61e8d6b3ac3a3cf2290 | sha256:3603045b543e1c0dfb27f126a3642e7f805e480b84c4781e3d848ace971cba7a | none |
| gemma4-e4b-q4-nodraft:test (local) | sha256:5473ef01661059c0640bbd8bf5710bdab107a4004a3490bdc6c41bf773263e4c | sha256:370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c | projector sha256:4cb21b935cd7e79daed76f3154e82f2f160ad7a9d8d22cb5f14c7b93d5fb38ba |
| qwen2.5:7b (installed) | sha256:845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e | sha256:2bada8a7450677000f678be90653b85d364de7db25eb5ea54136ada5f3933730 | none |
| qwen2.5:14b (installed) | sha256:7cdf5a0187d5c58cc5d369b255592f7841d1c4696d45a8c8a9489440385b22f6 | sha256:2049f5674b1e92b4464e5729975c9689fcfbf0b0e4443ccf10b5339f370f9a54 | none |

## 6. llama.cpp readiness

Ollama 0.40.2 keeps manifests in two places: the legacy C:\Users\ADMIN\.ollama\models\manifests\registry.ollama.ai\library and the new C:\Users\ADMIN\.ollama\models\manifests-v2\ollama.com\library. New pulls are written to both. Every blob is a plain GGUF file at C:\Users\ADMIN\.ollama\models\blobs\sha256-<digest>, and Ollama's own runner already opens these paths directly with `--model`.

| Model | GGUF path for llama-server |
|---|---|
| qwen2.5 7B Q4_K_M | C:\Users\ADMIN\.ollama\models\blobs\sha256-2bada8a7450677000f678be90653b85d364de7db25eb5ea54136ada5f3933730 |
| qwen2.5 7B Q8_0 | C:\Users\ADMIN\.ollama\models\blobs\sha256-3603045b543e1c0dfb27f126a3642e7f805e480b84c4781e3d848ace971cba7a |
| qwen2.5 14B Q4_K_M | C:\Users\ADMIN\.ollama\models\blobs\sha256-2049f5674b1e92b4464e5729975c9689fcfbf0b0e4443ccf10b5339f370f9a54 |
| Llama 3.1 8B Q4_K_M | C:\Users\ADMIN\.ollama\models\blobs\sha256-667b0c1932bc6ffc593ed1d03f895bf2dc8dc6df21db3042284a6f4416b06a29 |
| Llama 3.1 8B Q8_0 | C:\Users\ADMIN\.ollama\models\blobs\sha256-cc04e85e1f866a5ba87dd66b5260f0cb32354e2c66505e86a7ac3c0092272b7d |
| Gemma 4 E4B Q4_K_M | C:\Users\ADMIN\.ollama\models\blobs\sha256-370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c (draft for -md: sha256-05612e54110f8f68bade01dfcc546cdc6914d11dde0b650a65f263f0f87bbbd2, projector for --mmproj: sha256-4cb21b935cd7e79daed76f3154e82f2f160ad7a9d8d22cb5f14c7b93d5fb38ba, both text only runs can skip) |
| Gemma 4 E4B Q8_0 | C:\Users\ADMIN\.ollama\models\blobs\sha256-38e6c022cc27cf948a903d228c4485bb221f004e7b9a34e6c076f7e7aee22592 (projector sha256-7c52d53abc912c6f672efad69f14454dfd2daeca6aa4568620a8125d4c08b0e0) |
| Mistral 7B v0.3 Q4_K_M | C:\Users\ADMIN\.ollama\models\blobs\sha256-f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f |
| Mistral 7B v0.3 Q8_0 | C:\Users\ADMIN\.ollama\models\blobs\sha256-6e3f7757a149db5a1acc9d1e8efa55ca5ccb6e0bf402f312369a4eca0ad390a0 |

Installed: upstream llama.cpp b12835 CUDA 13.5 build plus its cudart files, unzipped to C:\Projects\BlockSys 2027\tools\llama.cpp-b12835-cuda13.5 (56 files, 845 MB). Nothing else was changed and PATH was not touched. Other options that were not used: the CUDA 12.4 build, `winget install ggml.llamacpp` (its manifest points to the Vulkan zip), a source build (needs CMake and MSVC), and the llama-server.exe bundled with Ollama (same build as Ollama, so not a second runtime).

Example launch, same file as Ollama, no second download:

```
"C:\Projects\BlockSys 2027\tools\llama.cpp-b12835-cuda13.5\llama-server.exe" -m C:\Users\ADMIN\.ollama\models\blobs\sha256-667b0c1932bc6ffc593ed1d03f895bf2dc8dc6df21db3042284a6f4416b06a29 -c 8192 -ngl 999 -np 1 --jinja --host 127.0.0.1 --port 8091 --no-webui
```

### 6.1 Smoke test of every blob in llama.cpp b12835

Same English prompt as section 4, `/v1/chat/completions`, temperature 0, seed 42, max_tokens 256, `--jinja` (chat template taken from the GGUF), `chat_template_kwargs.enable_thinking=false` for Gemma, Ollama unloaded first. VRAM used is the nvidia-smi delta while the server held the model.

| Model | Loads | VRAM used at 8k | Fits fully on GPU | Decode tok/s llama.cpp | Decode tok/s Ollama | Tokens llama.cpp / Ollama | Same text over 3 runs |
|---|---|---|---|---|---|---|---|
| qwen2.5 7B Q4_K_M | yes | 4876 MiB | yes | 66.1 | 67.6 | 102 / 102 | yes |
| qwen2.5 7B Q8_0 | yes | 7737 MiB | yes | 41.6 | 42.4 | 124 / 94 | yes |
| qwen2.5 14B Q4_K_M | yes | 9949 MiB | yes | 33.6 | 35.1 | 161 / 177 | yes |
| Llama 3.1 8B Q4_K_M | yes | 5641 MiB | yes | 64.0 | 64.4 | 155 / 152 | yes |
| Llama 3.1 8B Q8_0 | yes | 8869 MiB | yes | 39.4 | 39.8 | 177 / 164 | yes |
| Gemma 4 E4B Q4_K_M, no draft | yes | 3453 MiB | yes | 76.0 | 75.1 | 144 / 144 | yes |
| Gemma 4 E4B Q8_0 | yes | 5223 MiB | yes | 55.8 | 56.0 | 155 / 163 | yes |
| Mistral 7B v0.3 Q4_K_M | yes | 5363 MiB | yes | 68.6 | 68.0 | 174 / 147 | yes |
| Mistral 7B v0.3 Q8_0 | yes | 8475 MiB | yes | 41.8 | 41.3 | 142 / 141 | yes |

All nine files load and run fully on the GPU in upstream llama.cpp. Decode speed is within about 5 percent of Ollama. Output length differs from Ollama for 7 of 9 files at temperature 0, so the two runtimes already give different text for the same weights. That is the effect the runtime factor needs, and it also means the prompt rendering must be logged per runtime. Prompt tok/s is not reported for this run, because llama-server reused its prompt cache and processed only 5 new tokens per timed request.

## 7. Problems and notes

1. Runtime factor is weaker than planned. Ollama 0.40.2 is a front end over its own llama-server build (commit 631109b34), so "Ollama vs llama.cpp" now means Ollama's fork, prompt rendering and default flags against upstream llama.cpp b12835 (commit dc8e7ebf5). Pin both builds and log the exact server arguments for each run.
2. Gemma 4 Q4 uses a draft model and Q8 does not, and they come from different conversion pipelines (section 5.1). Use the no draft variant for Q4 against Q8 comparisons.
3. Gemma 4 thinking is on by default. Always send `think: false`.
4. Mistral 7B v0.3 Bangla is poor. On the Bangla capital question, Q4 mixed in an invented "Bangladesh University" and Q8 gave a wrong, garbled answer. It is fine for English tasks but weak for the Bangla task. Llama 3.1 and Gemma 4 answered correctly, and Gemma 4 gave the cleanest Bangla. Qwen2.5 7B mixed Cyrillic letters into a Bangla word.
5. ollama ps SIZE is wrong for some Gemma 4 runs under the llamacpp runner (313 MB and 3.6 GB shown), so VRAM in section 4 comes from nvidia-smi. Gemma 4 Q8 used only 6.4 GB of VRAM for an 8.0 GB file, which suggests that part of the model, probably the per layer embedding table, stays in system RAM even though ollama ps says 100% GPU. Gemma 4 prompt processing is also slow (about 40 tok/s against 120 to 300 for the others), which fits that explanation. Not confirmed.
6. Desktop apps hold about 0.7 to 1.0 GB of VRAM. The largest config (qwen2.5:14b Q4 at 8k) left about 1.6 GB free. 8 parallel requests will need more KV cache and may not fit for 14B or the Q8 models without lowering per slot context.
7. RAM is 16 GB in single channel, with 3 to 6 GB free. CPU only runs of the Q8 models will be slow and may page. Close other apps before the CPU runs.
8. GPU power cap shows 144 W. Record it, since tokens per second depends on it.
9. The Ollama app offers an update to 0.40.19. Keep 0.40.2 until the grid is finished, or record the version per run.
10. `ollama create` with tag `:local` produced a model the server could not find (server read it as `:latest`). It was recreated as `gemma4-e4b-q4-nodraft:test` and the broken manifest file was removed. The test tag shares all blobs, so it uses no extra disk.
11. llama-server reuses the KV cache of a matching prompt prefix by default (`cache_prompt`). Ollama also keeps a prompt cache. A cached prefix can change numerics against a fresh run, so for flip measurements send `"cache_prompt": false` to llama-server, or restart between items, and treat Ollama's cache as part of its configuration.
12. llama.cpp b12835 logs tokenizer warnings for the Gemma 4 Q4 file: `control-looking token: 50 '<|tool_response>' was not control-type` and `'</s>' is a normal token here, removing it from EOG list`. Output was normal. The upstream server does not use the Gemma draft file unless `-md` is passed, so upstream Gemma Q4 runs use the same plain decoding path as Q8.
13. With no API key set, b12835 warns that CORS allows all origins. Keep `--host 127.0.0.1`.
14. qwen2.5:7b-instruct-q8_0 shows manifest 2d9500c94841 in ollama list (manifests-v2) while its legacy copy has a different manifest hash (9574597424af). Both point to the same model blob. Use the v2 ID.
