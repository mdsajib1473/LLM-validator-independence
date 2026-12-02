import collections
import hashlib
import json
import os
import random

import pyarrow.parquet as pq

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(ROOT, "data", "eval")
SEED = 2027
N = 1000
LABELS = ["entailment", "neutral", "contradiction"]
INT_NAMES = {0: "entailment", 1: "neutral", 2: "contradiction"}


def load_mnli():
    rows = pq.read_table(os.path.join(RAW, "mnli_validation_matched.parquet"),
                         columns=["pairID", "premise", "hypothesis", "genre", "label"]).to_pylist()
    return [{"src_id": r["pairID"], "premise": r["premise"], "hypothesis": r["hypothesis"],
             "label": INT_NAMES[r["label"]], "genre": r["genre"]} for r in rows if r["label"] in INT_NAMES]


def load_snli():
    rows = pq.read_table(os.path.join(RAW, "snli_test.parquet")).to_pylist()
    return [{"src_id": "snli_test_%d" % i, "premise": r["premise"], "hypothesis": r["hypothesis"],
             "label": INT_NAMES[r["label"]]} for i, r in enumerate(rows) if r["label"] in INT_NAMES]


def load_xnli_bn():
    out = []
    with open(os.path.join(RAW, "xnli_bn_extract", "xnli_bn", "test.jsonl"), encoding="utf8") as f:
        for i, line in enumerate(f):
            r = json.loads(line)
            if r["label"] in LABELS:
                out.append({"src_id": "xnli_bn_test_%d" % i, "premise": r["sentence1"],
                            "hypothesis": r["sentence2"], "label": r["label"]})
    return out


def stratified(rows, n, seed):
    rng = random.Random(seed)
    by = collections.defaultdict(list)
    for r in rows:
        by[r["label"]].append(r)
    quotas = {lab: n // len(LABELS) for lab in LABELS}
    for lab in LABELS[: n - sum(quotas.values())]:
        quotas[lab] += 1
    picked = []
    for lab in LABELS:
        pool = sorted(by[lab], key=lambda r: r["src_id"])
        picked.extend(rng.sample(pool, quotas[lab]))
    rng.shuffle(picked)
    return picked


def text_of(r):
    return "Premise: " + r["premise"].strip() + "\nHypothesis: " + r["hypothesis"].strip()


def main():
    os.makedirs(OUT, exist_ok=True)
    tasks = {"mnli_en": load_mnli(), "snli_en": load_snli(), "xnli_bn": load_xnli_bn()}
    manifest = {"seed": SEED, "n": N, "labels": LABELS, "tasks": {}}
    for name, rows in tasks.items():
        sub = stratified(rows, N, SEED)
        path = os.path.join(OUT, name + ".jsonl")
        with open(path, "w", encoding="utf8", newline="\n") as f:
            for i, r in enumerate(sub):
                item = {"id": "%s-%04d" % (name, i), "text": text_of(r), "label": r["label"],
                        "premise": r["premise"].strip(), "hypothesis": r["hypothesis"].strip(),
                        "src_id": r["src_id"]}
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        counts = collections.Counter(r["label"] for r in sub)
        majority = max(counts.values()) / len(sub)
        digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        manifest["tasks"][name] = {"source_rows": len(rows), "file": os.path.relpath(path, ROOT),
                                   "sha256": digest, "label_counts": dict(counts),
                                   "majority_baseline": round(majority, 4)}
        print(name, "source", len(rows), "counts", dict(counts), "majority baseline %.3f" % majority)
    with open(os.path.join(OUT, "subsets_manifest.json"), "w", encoding="utf8") as f:
        json.dump(manifest, f, indent=1)


if __name__ == "__main__":
    main()
