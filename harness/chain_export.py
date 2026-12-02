import json
import os
import random

import grid_analysis as ga
import sizing_study as ss
from models import MODELS

ROOT = ga.ROOT
OUT = os.path.join(ROOT, "results", "chain")
SAMPLE = 200
SEED = 2027
QS = [4, 5]
CROSS = ["qwen2.5-14b-q4", "llama3.1-8b-q4", "gemma4-e4b-q8", "mistral-7b-q4", "phi4-14b-q4"]
REPLICA_BUILD = "qwen2.5-14b-q4"
REPLICAS = ["ref", "ollama", "fa_off", "ubatch512", "c4x3072"]
CHAIN_CODE = {0: 0, 1: 1, 2: 2}
ABSTAIN = 255


def main():
    committees = {"cross_family": [(m, "ref") for m in CROSS], "replicas_qwen14": [(REPLICA_BUILD, v) for v in REPLICAS]}
    fams = [MODELS[m]["family"] for m in CROSS]
    assert len(set(fams)) == 5
    runs = {}
    for name, members in committees.items():
        for m, v in members:
            runs[(m, v)] = ga.load_run(m, v)
    items = []
    for ti, t in enumerate(ga.TASKS):
        ids = sorted(json.loads(l)["id"] for l in open(os.path.join(ROOT, "data", "eval", t + ".jsonl"), encoding="utf8") if l.strip())
        sample = sorted(random.Random(SEED).sample(ids, SAMPLE))
        for i in sample:
            gold = ga.CODE[runs[committees["cross_family"][0]]["rows"][i]["gold"]]
            rec = {"task": t, "item_id": i, "chain_id": (ti + 1) * 100000 + int(i.rsplit("-", 1)[1]), "gold": gold, "committees": {}}
            for name, members in committees.items():
                votes = {mv: [ga.label(runs[mv]["rows"][i]) if ga.label(runs[mv]["rows"][i]) < ga.PF else -1] for mv in members}
                chain_votes = [ABSTAIN if votes[mv][0] < 0 else CHAIN_CODE[votes[mv][0]] for mv in members]
                x, y, z = ss.rel_counts(members, votes, [gold], 0)
                offline = {}
                for q in QS:
                    o = ss.outcome(x, y, z, 0, q)
                    c = [0, 0, 0]
                    for v in chain_votes:
                        if v != ABSTAIN:
                            c[v] += 1
                    lab = next((l for l in range(3) if c[l] >= q), None)
                    offline[str(q)] = {"outcome": ["correct_accept", "wrong_accept", "no_quorum"][o], "label": lab}
                rec["committees"][name] = {"votes": chain_votes, "offline": offline}
            items.append(rec)
    meta = {"sample_per_task": SAMPLE, "seed": SEED, "qs": QS, "label_code": {"entailment": 0, "neutral": 1, "contradiction": 2, "abstain": ABSTAIN},
            "committees": {k: ["%s:%s" % mv for mv in v] for k, v in committees.items()},
            "offline_rule": "sizing_study.rel_counts and sizing_study.outcome with f = 0"}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "replay_input.json"), "w", encoding="utf8") as f:
        json.dump({"meta": meta, "items": items}, f, ensure_ascii=False, indent=1)
    print(len(items), "items")


if __name__ == "__main__":
    main()
