import collections
import hashlib
import json
import os

import pyarrow.parquet as pq

from build_subsets import INT_NAMES, LABELS, RAW, ROOT, SEED, stratified, text_of

OUT = os.path.join(ROOT, "data", "dev")
EVAL = os.path.join(ROOT, "data", "eval")
N = 150


def load_mnli_mm():
    rows = pq.read_table(os.path.join(RAW, "mnli_validation_mismatched.parquet"),
                         columns=["pairID", "premise", "hypothesis", "genre", "label"]).to_pylist()
    return [{"src_id": "mm_" + r["pairID"], "premise": r["premise"], "hypothesis": r["hypothesis"],
             "label": INT_NAMES[r["label"]]} for r in rows if r["label"] in INT_NAMES]


def load_snli_val():
    rows = pq.read_table(os.path.join(RAW, "snli_validation.parquet")).to_pylist()
    return [{"src_id": "snli_val_%d" % i, "premise": r["premise"], "hypothesis": r["hypothesis"],
             "label": INT_NAMES[r["label"]]} for i, r in enumerate(rows) if r["label"] in INT_NAMES]


def load_xnli_bn_val():
    out = []
    with open(os.path.join(RAW, "xnli_bn_extract", "xnli_bn", "validation.jsonl"), encoding="utf8") as f:
        for i, line in enumerate(f):
            r = json.loads(line)
            if r["label"] in LABELS:
                out.append({"src_id": "xnli_bn_val_%d" % i, "premise": r["sentence1"], "hypothesis": r["sentence2"],
                            "label": r["label"]})
    return out


def key(p, h):
    return (" ".join(p.split()).lower(), " ".join(h.split()).lower())


def eval_keys(task):
    with open(os.path.join(EVAL, task + ".jsonl"), encoding="utf8") as f:
        return {key(r["premise"], r["hypothesis"]) for r in map(json.loads, f)}


def main():
    os.makedirs(OUT, exist_ok=True)
    tasks = {"mnli_en": load_mnli_mm(), "snli_en": load_snli_val(), "xnli_bn": load_xnli_bn_val()}
    manifest = {"seed": SEED, "n": N, "purpose": "prompt format selection only, disjoint from data/eval", "tasks": {}}
    for name, rows in tasks.items():
        ek = eval_keys(name)
        before = len(rows)
        rows = [r for r in rows if key(r["premise"], r["hypothesis"]) not in ek]
        sub = stratified(rows, N, SEED)
        path = os.path.join(OUT, name + ".jsonl")
        with open(path, "w", encoding="utf8", newline="\n") as f:
            for i, r in enumerate(sub):
                f.write(json.dumps({"id": "%s-dev-%04d" % (name, i), "text": text_of(r), "label": r["label"],
                                    "premise": r["premise"].strip(), "hypothesis": r["hypothesis"].strip(),
                                    "src_id": r["src_id"]}, ensure_ascii=False) + "\n")
        counts = collections.Counter(r["label"] for r in sub)
        manifest["tasks"][name] = {"source_rows": before, "removed_overlap_with_eval": before - len(rows),
                                   "label_counts": dict(counts), "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()}
        print(name, "source", before, "overlap removed", before - len(rows), dict(counts))
    with open(os.path.join(OUT, "dev_manifest.json"), "w", encoding="utf8") as f:
        json.dump(manifest, f, indent=1)


if __name__ == "__main__":
    main()
