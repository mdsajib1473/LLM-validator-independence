import json
import os
import re

import jinja2

from gguf_meta import read_meta, token_text
from models import MODELS, blob_path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, "config", "templates")

LABELS = ["entailment", "neutral", "contradiction"]

DESCRIPTIONS = {
    "entailment": "Entailment: the hypothesis is definitely true given the premise.",
    "neutral": "Neutral: the hypothesis might be true or might be false given the premise.",
    "contradiction": "Contradiction: the hypothesis is definitely false given the premise.",
}

PERMS = {
    0: ["entailment", "neutral", "contradiction"],
    1: ["neutral", "contradiction", "entailment"],
    2: ["contradiction", "entailment", "neutral"],
}

LETTERS = ["A", "B", "C"]

TASK_PREFIX = {
    "mnli_en": "",
    "snli_en": "",
    "xnli_bn": "The premise and hypothesis are in Bangla.\n",
}

FORMATS = {
    "letters-p0": {"kind": "letters", "perm": 0, "version": "nli-itemfirst-v1", "max_tokens": 4},
    "letters-p1": {"kind": "letters", "perm": 1, "version": "nli-itemfirst-v1-p1", "max_tokens": 4},
    "letters-p2": {"kind": "letters", "perm": 2, "version": "nli-itemfirst-v1-p2", "max_tokens": 4},
    "words": {"kind": "words", "perm": 0, "version": "nli-itemfirst-words-v1", "max_tokens": 8},
}
DEFAULT_FORMAT = "letters-p0"
PROMPT_VERSION = FORMATS[DEFAULT_FORMAT]["version"]

ANSWER_RE = re.compile(r"^\s*\(?([ABC])\)?(?:[\s.:,)]|$)")
WORD_RE = re.compile(r"^\s*\**\s*(entailment|neutral|contradiction)\s*\**\s*(?:[\s.:,)!]|$)", re.IGNORECASE)


def prompt_version(fmt=DEFAULT_FORMAT):
    return FORMATS[fmt]["version"]


def letter_map(perm=0):
    return dict(zip(LETTERS, PERMS[perm]))


def instruction(task, fmt=DEFAULT_FORMAT):
    f = FORMATS[fmt]
    lines = ["", "", TASK_PREFIX[task] + "Task: decide the relation between the premise and the hypothesis above."]
    if f["kind"] == "letters":
        for letter, label in zip(LETTERS, PERMS[f["perm"]]):
            lines.append(letter + ". " + DESCRIPTIONS[label])
        lines.append("Answer with a single letter: A, B or C.")
    else:
        for label in LABELS:
            lines.append("- " + DESCRIPTIONS[label])
        lines.append("Answer with a single word: entailment, neutral or contradiction.")
    return "\n".join(lines)


def user_message(task, item, fmt=DEFAULT_FORMAT):
    return item["text"] + instruction(task, fmt)


def _raise(msg):
    raise jinja2.exceptions.TemplateError(msg)


def _env():
    env = jinja2.Environment(trim_blocks=True, lstrip_blocks=True, extensions=["jinja2.ext.loopcontrols"])
    env.filters["tojson"] = lambda x, indent=None, ensure_ascii=False: json.dumps(x, indent=indent, ensure_ascii=ensure_ascii)
    env.globals["raise_exception"] = _raise
    env.globals["strftime_now"] = lambda fmt: "26 Jul 2024"
    return env


class Renderer:
    def __init__(self, model_key):
        self.key = model_key
        path = blob_path(model_key)
        meta = read_meta(path)
        self.bos_id = meta.get("tokenizer.ggml.bos_token_id")
        self.eos_id = meta.get("tokenizer.ggml.eos_token_id")
        tt = token_text(path, [self.bos_id, self.eos_id])
        self.bos_text = tt.get(self.bos_id, "")
        self.eos_text = tt.get(self.eos_id, "")
        self.add_bos_flag = meta.get("tokenizer.ggml.add_bos_token")
        with open(os.path.join(TEMPLATES, model_key + ".jinja"), encoding="utf8") as f:
            self.template_src = f.read()
        self.template = _env().from_string(self.template_src)

    def render(self, content):
        kwargs = {"messages": [{"role": "user", "content": content}], "add_generation_prompt": True,
                  "bos_token": self.bos_text, "eos_token": self.eos_text}
        if MODELS[self.key]["family"] == "gemma4":
            kwargs["enable_thinking"] = False
        if MODELS[self.key]["family"] == "llama3.1":
            kwargs["date_string"] = "26 Jul 2024"
        return self.template.render(**kwargs)

    def raw_prompt(self, content, strip_bos):
        s = self.render(content)
        if strip_bos and self.bos_text and s.startswith(self.bos_text):
            s = s[len(self.bos_text):]
        return s


def parse_letter(text):
    m = ANSWER_RE.match(text or "")
    return m.group(1) if m else None


def parse_answer(text, fmt=DEFAULT_FORMAT):
    f = FORMATS[fmt]
    if f["kind"] == "letters":
        letter = parse_letter(text)
        return letter_map(f["perm"])[letter] if letter else None
    m = WORD_RE.match(text or "")
    return m.group(1).lower() if m else None
