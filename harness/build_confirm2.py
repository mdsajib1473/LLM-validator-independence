import collections
import glob
import hashlib
import json
import os

from build_subsets import LABELS, ROOT, load_xnli_bn, stratified, text_of

OUT = os.path.join(ROOT, "data", "confirm")
SEED = 2029
N = 1000
TASK = "xnli_bn"
FILE = "xnli_bn_2.jsonl"


def text_hash(premise, hypothesis):
    norm = " ".join(premise.split()).lower() + "\n" + " ".join(hypothesis.split()).lower()
    return hashlib.sha256(norm.encode("utf8")).hexdigest()


def used_hashes():
    hs = set()
    files = []
    for split in ("eval", "dev", "confirm"):
        for p in sorted(glob.glob(os.path.join(ROOT, "data", split, "*.jsonl"))):
            if os.path.basename(p) == FILE:
                continue
            files.append(os.path.relpath(p, ROOT))
            with open(p, encoding="utf8") as f:
                for l in f:
                    if l.strip():
                        r = json.loads(l)
                        hs.add(text_hash(r["premise"], r["hypothesis"]))
    return hs, files


def main():
    banned, files = used_hashes()
    rows = load_xnli_bn()
    keep = [r for r in rows if text_hash(r["premise"], r["hypothesis"]) not in banned]
    n = min(N, len(keep))
    if n < N:
        print("only %d unused items remain; using all of them" % len(keep))
    sub = stratified(keep, n, SEED)
    path = os.path.join(OUT, FILE)
    with open(path, "w", encoding="utf8", newline="\n") as f:
        for i, r in enumerate(sub):
            f.write(json.dumps({"id": "%s-confirm2-%04d" % (TASK, i), "text": text_of(r), "label": r["label"],
                                "premise": r["premise"].strip(), "hypothesis": r["hypothesis"].strip(),
                                "src_id": r["src_id"]}, ensure_ascii=False) + "\n")
    hs = [text_hash(r["premise"], r["hypothesis"]) for r in sub]
    overlap = sum(1 for h in hs if h in banned)
    counts = collections.Counter(r["label"] for r in sub)
    manifest = {"seed": SEED, "n_target": N, "n": len(sub), "labels": LABELS, "task": TASK, "source": "XNLI Bangla test, same source split as data/eval",
                "disjoint_from": files, "hash": "sha256 of whitespace-normalized lowercased premise and hypothesis",
                "banned_hashes": len(banned), "source_rows": len(rows), "removed_as_used": len(rows) - len(keep), "file": os.path.relpath(path, ROOT),
                "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(), "label_counts": dict(counts),
                "overlap_with_used": overlap, "duplicate_hashes_within": len(hs) - len(set(hs))}
    with open(os.path.join(OUT, "confirm2_manifest.json"), "w", encoding="utf8") as f:
        json.dump(manifest, f, indent=1)
    print(TASK, "source", len(rows), "removed", len(rows) - len(keep), "remaining", len(keep), "picked", len(sub), dict(counts),
          "overlap", overlap, "dup", len(hs) - len(set(hs)))
    print("disjoint from", ", ".join(files))


if __name__ == "__main__":
    main()
