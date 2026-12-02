import collections
import hashlib
import json
import os

from build_subsets import LABELS, ROOT, load_mnli, load_snli, load_xnli_bn, stratified, text_of

OUT = os.path.join(ROOT, "data", "confirm")
SEED = 2028
N = 1000
TASKS = ["mnli_en", "snli_en", "xnli_bn"]


def text_hash(premise, hypothesis):
    norm = " ".join(premise.split()).lower() + "\n" + " ".join(hypothesis.split()).lower()
    return hashlib.sha256(norm.encode("utf8")).hexdigest()


def used_hashes():
    hs = set()
    for split in ("eval", "dev"):
        for t in TASKS:
            with open(os.path.join(ROOT, "data", split, t + ".jsonl"), encoding="utf8") as f:
                for l in f:
                    if l.strip():
                        r = json.loads(l)
                        hs.add(text_hash(r["premise"], r["hypothesis"]))
    return hs


def main():
    os.makedirs(OUT, exist_ok=True)
    banned = used_hashes()
    loaders = {"mnli_en": load_mnli, "snli_en": load_snli, "xnli_bn": load_xnli_bn}
    manifest = {"seed": SEED, "n": N, "labels": LABELS, "source": "same source split as data/eval",
                "disjoint_from": "every item in data/eval and data/dev, all tasks, by sha256 of whitespace-normalized lowercased premise and hypothesis",
                "banned_hashes": len(banned), "tasks": {}}
    for t in TASKS:
        rows = loaders[t]()
        keep = [r for r in rows if text_hash(r["premise"], r["hypothesis"]) not in banned]
        sub = stratified(keep, N, SEED)
        path = os.path.join(OUT, t + ".jsonl")
        with open(path, "w", encoding="utf8", newline="\n") as f:
            for i, r in enumerate(sub):
                f.write(json.dumps({"id": "%s-confirm-%04d" % (t, i), "text": text_of(r), "label": r["label"],
                                    "premise": r["premise"].strip(), "hypothesis": r["hypothesis"].strip(),
                                    "src_id": r["src_id"]}, ensure_ascii=False) + "\n")
        hs = [text_hash(r["premise"], r["hypothesis"]) for r in sub]
        overlap = sum(1 for h in hs if h in banned)
        counts = collections.Counter(r["label"] for r in sub)
        manifest["tasks"][t] = {"source_rows": len(rows), "removed_as_used": len(rows) - len(keep), "file": os.path.relpath(path, ROOT),
                                "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(), "label_counts": dict(counts),
                                "overlap_with_eval_or_dev": overlap, "duplicate_hashes_within": len(hs) - len(set(hs))}
        print(t, "source", len(rows), "removed", len(rows) - len(keep), "picked", len(sub), dict(counts), "overlap", overlap,
              "dup", len(hs) - len(set(hs)))
    with open(os.path.join(OUT, "confirm_manifest.json"), "w", encoding="utf8") as f:
        json.dump(manifest, f, indent=1)


if __name__ == "__main__":
    main()
