import csv
import itertools
import json
import math
import os
import random
import statistics
import time
from collections import Counter
from operator import mul

import confirm_analysis as ca
import grid_analysis as ga
import sizing_study as ss

ROOT = ga.ROOT
OUT = os.path.join(ROOT, "results", "sizing")
PREFIX = "bangla_recalibration_"
BN = "xnli_bn"
MN = "mnli_en"
PHI4 = ca.PHI4
ALL_BUILDS = ca.ALL_BUILDS
NO_PHI4 = [b for b in ALL_BUILDS if b != PHI4]
TYPES = ss.TYPES
M = 2000
RHO_CAP = 0.999
SEED = ss.SEED
BOOT = ss.BOOT
LIMIT = 0.05
LETTER_ORDER = ss.LETTER_ORDER
ND = statistics.NormalDist()
r4 = ss.r4
quant = ss.quant


def bvn(a, b, r):
    if abs(r) < 1e-12:
        return ND.cdf(a) * ND.cdf(b)
    th = math.asin(r)
    steps = 200
    h = th / steps

    def g(x):
        c = math.cos(x)
        return math.exp(-(a * a - 2 * a * b * math.sin(x) + b * b) / (2 * c * c)) / (2 * math.pi)
    tot = g(0) + g(th) + sum((4 if i % 2 else 2) * g(i * h) for i in range(1, steps))
    return ND.cdf(a) * ND.cdf(b) + tot * h / 3


def tetra(e1, e2, p11):
    e1 = min(max(e1, 1e-4), 1 - 1e-4)
    e2 = min(max(e2, 1e-4), 1 - 1e-4)
    a, b = ND.inv_cdf(e1), ND.inv_cdf(e2)
    lo, hi = -RHO_CAP, RHO_CAP
    if p11 >= bvn(a, b, hi):
        return hi
    if p11 <= bvn(a, b, lo):
        return lo
    for _ in range(40):
        mid = (lo + hi) / 2
        if bvn(a, b, mid) < p11:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def chol(R):
    n = len(R)
    for lam in (0.0, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
        A = [[R[i][j] * (1 - lam) + (lam if i == j else 0.0) for j in range(n)] for i in range(n)]
        L = [[0.0] * n for _ in range(n)]
        ok = True
        for i in range(n):
            for j in range(i + 1):
                s = A[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
                if i == j:
                    if s <= 1e-9:
                        ok = False
                        break
                    L[i][i] = math.sqrt(s)
                else:
                    L[i][j] = s / L[j][j]
            if not ok:
                break
        if ok:
            return L, lam
    raise ValueError("no cholesky")


class Fit:
    def __init__(self, errs):
        self.errs = errs
        self.phi = {}
        self.tet = {}
        self.n = len(next(iter(errs.values())))

    def key(self, a, b):
        return (a, b) if a <= b else (b, a)

    def pphi(self, a, b):
        k = self.key(a, b)
        if k not in self.phi:
            self.phi[k] = ga.phi_lists(self.errs[a], self.errs[b])
        return self.phi[k]

    def phibar(self, sub):
        vals = [self.pphi(a, b) for a, b in itertools.combinations(sub, 2)]
        vals = [v for v in vals if v is not None]
        return sum(vals) / len(vals) if vals else 0.0

    def rho(self, a, b):
        k = self.key(a, b)
        if k not in self.tet:
            x, y = self.errs[a], self.errs[b]
            e1, e2 = sum(x) / self.n, sum(y) / self.n
            p11 = sum(p * q for p, q in zip(x, y)) / self.n
            self.tet[k] = tetra(e1, e2, p11)
        return self.tet[k]


def draws(sub, corr, seed):
    h = len(sub)
    R = [[1.0 if i == j else corr.rho(sub[i], sub[j]) for j in range(h)] for i in range(h)]
    L, lam = chol(R)
    rng = random.Random(seed)
    X, U = [], []
    for _ in range(M):
        z = [rng.gauss(0, 1) for _ in range(h)]
        y = [rng.gauss(0, 1) for _ in range(h)]
        X.append([sum(L[i][k] * z[k] for k in range(i + 1)) for i in range(h)])
        U.append([ND.cdf(sum(L[i][k] * y[k] for k in range(i + 1))) for i in range(h)])
    return X, U, lam


def votes_dist(sub, X, U, t, acc, wrong, gfreq, seed):
    th = [ND.inv_cdf(min(max(1 - acc[(mv, t)], 1e-6), 1 - 1e-6)) for mv in sub]
    grng = random.Random("%s|gold|%s" % (seed, t))
    golds = [grng.choices(range(3), weights=gfreq)[0] for _ in range(M)]
    cnt = Counter()
    for d in range(M):
        g = golds[d]
        c = [0, 0, 0]
        for j, mv in enumerate(sub):
            if X[d][j] >= th[j]:
                c[0] += 1
                continue
            p = wrong[mv[0]][g]
            u = U[d][j]
            if u < p[0]:
                c[1] += 1
            elif u < p[0] + p[1]:
                c[2] += 1
        cnt[tuple(c)] += 1
    return {k: v / M for k, v in cnt.items()}


def weights(rng, N):
    w = [0] * N
    for j in rng.choices(range(N), k=N):
        w[j] += 1
    return w


def wrong_from(gold, labs):
    out = {}
    for g in range(3):
        w = [l for l in LETTER_ORDER if l != g]
        c = [0.5, 0.5, 0.5]
        for gi, lab in zip(gold, labs):
            if gi != g or lab == gi:
                continue
            c[2 if lab == ga.PF else w.index(lab)] += 1
        s = sum(c)
        out[g] = [x / s for x in c]
    return out


def labs_of(D, mv, t):
    return [ga.PF if v < 0 else v for v in D["votes"][(mv, t)]]


def recode_phi4(D, t):
    target = (PHI4, "ref")
    gold = D["gold"][t]
    others = [(m, "ref") for m in NO_PHI4 if ((m, "ref"), t) in D["votes"]]
    new, moved = [], 0
    for i, v in enumerate(D["votes"][(target, t)]):
        if v >= 0:
            new.append(v)
            continue
        g = gold[i]
        w = [l for l in LETTER_ORDER if l != g]
        c = Counter(D["votes"][(mv, t)][i] for mv in others)
        new.append(max(w, key=lambda l: (c[l], -w.index(l))))
        moved += 1
    D2 = dict(D)
    D2["votes"] = dict(D["votes"])
    D2["votes"][(target, t)] = new
    return D2, moved, len(others)


def evaluate(name, builds, t, D, models, corrs, frozen, seedtag):
    ss.BUILDS = builds
    P = ss.pools(D["runs"])
    grid = ss.cells()
    vec, emp, pred = {}, {}, {}
    N = len(D["ids"][t])
    tv = {mv: D["votes"][(mv, t)] for mv in D["all_runs"]}
    r4m = {k: s for k, s in models.items() if s["rule"] == "R4"}
    r123 = {k: s for k, s in models.items() if s["rule"] != "R4"}
    lams = Counter()
    for ty in TYPES:
        for h in range(2, 10):
            subs = P[(ty, h)]["subsets"]
            need = [c for c in grid if c[0] - c[2] == h]
            if not subs or not need:
                continue
            sims = {k: [] for k in r4m}
            for k, s in enumerate(subs):
                seed = ("%s|%s|%s|%d|%d|%d" % (seedtag, name, ty, h, k, SEED)) if seedtag else ("%s|%s|%d|%d|%d" % (name, ty, h, k, SEED))
                for cn, corr in corrs.items():
                    use = [mk for mk, sp in r4m.items() if sp["corr"] == cn]
                    if not use:
                        continue
                    X, U, lam = draws(list(s), corr, seed)
                    lams[(cn, lam)] += 1
                    for mk in use:
                        sp = r4m[mk]
                        sims[mk].append(votes_dist(list(s), X, U, t, sp["acc"], sp["wrong"], sp["gfreq"], seed))
            per_item = [Counter() for _ in range(N)]
            for s in subs:
                for i in range(N):
                    per_item[i][ss.rel_counts(s, tv, D["gold"][t], i)] += 1
            S = len(subs)
            info = {}
            for mk, sp in r123.items():
                key = id(sp["acc"])
                if key in info:
                    continue
                info[key] = []
                for s in subs:
                    ps = [sp["acc"][(mv, t)] for mv in s]
                    pb = sum(ps) / len(ps)
                    ph = frozen.phibar(s)
                    info[key].append((ss.dist_hetero(ps), pb, ph, ss.dist_bb(h, pb, max(0.0, ph))))
            for n, q, f in need:
                ca_, wa, nq = [0.0] * N, [0.0] * N, [0.0] * N
                for i in range(N):
                    for (x, y, z), c in per_item[i].items():
                        (ca_, wa, nq)[ss.outcome(x, y, z, f, q)][i] += c / S
                key = (ty, t, n, q, f)
                vec[key] = (wa, nq)
                emp[key] = (sum(wa) / N, sum(nq) / N)
                pr = {}
                for mk, sp in r123.items():
                    acc_ = [0.0, 0.0, 0.0]
                    for d1, pb, ph, d3 in info[id(sp["acc"])]:
                        if sp["rule"] == "R1":
                            o = ss.eval_dist(d1, f, q)
                        elif sp["rule"] == "R2":
                            ne = max(1, int(math.floor(n / (1 + (n - 1) * ph) + 0.5)))
                            o = ss.eval_dist(ss.dist_hetero([pb] * max(ne - f, 0)), f, math.ceil(q * ne / n))
                        else:
                            o = ss.eval_dist(d3, f, q)
                        for j in range(3):
                            acc_[j] += o[j] / S
                    pr[mk] = (acc_[1], acc_[2])
                for mk in r4m:
                    acc_ = [0.0, 0.0, 0.0]
                    for sim in sims[mk]:
                        o = ss.eval_dist(sim, f, q)
                        for j in range(3):
                            acc_[j] += o[j] / S
                    pr[mk] = (acc_[1], acc_[2])
                pred[key] = pr
            print(seedtag or "orig", name, t, ty, h, len(subs), time.strftime("%H:%M:%S"), flush=True)
    return {"vec": vec, "emp": emp, "pred": pred, "lams": dict((("%s lam %.2f" % k), v) for k, v in lams.items())}


def point(res, models):
    out = {}
    keys = list(res["emp"])
    for mk in models:
        ew = [abs(res["pred"][k][mk][0] - res["emp"][k][0]) for k in keys]
        en = [abs(res["pred"][k][mk][1] - res["emp"][k][1]) for k in keys]
        out[mk] = {"mae": sum(ew + en) / (2 * len(keys)), "mae_wrong_accept": sum(ew) / len(keys), "mae_no_quorum": sum(en) / len(keys), "cells": len(keys)}
        for ty in TYPES:
            kt = [i for i, k in enumerate(keys) if k[0] == ty]
            if kt:
                out[mk][ty] = (sum(ew[i] + en[i] for i in kt) / (2 * len(kt)), len(kt))
    return out


def boot(res, models, N):
    keys = list(res["emp"])
    rng = random.Random(SEED)
    mae = {mk: [] for mk in models}
    mt = {(mk, ty): [] for mk in models for ty in TYPES}
    for _ in range(BOOT):
        w = weights(rng, N)
        cur = {k: (sum(map(mul, w, res["vec"][k][0])) / N, sum(map(mul, w, res["vec"][k][1])) / N) for k in keys}
        for mk in models:
            es = {}
            for k in keys:
                pw, pn = res["pred"][k][mk]
                es.setdefault(k[0], []).append(abs(pw - cur[k][0]) + abs(pn - cur[k][1]))
            allv = [e for lst in es.values() for e in lst]
            mae[mk].append(sum(allv) / (2 * len(allv)))
            for ty, lst in es.items():
                mt[(mk, ty)].append(sum(lst) / (2 * len(lst)))

    def ci(xs):
        return [r4(quant(xs, 0.025)), r4(quant(xs, 0.975))] if xs else [None, None]
    return {"mae": {mk: ci(v) for mk, v in mae.items()}, "type": {k: ci(v) for k, v in mt.items() if v}}


def r4spec(accname, corr, wrong, A):
    acc, gf = A[accname]
    return {"rule": "R4", "acc": acc, "corr": corr, "wrong": wrong, "gfreq": gf, "accname": accname}


def model_set(A, wrongs, r123_vars, factorial):
    models = {}
    for v, accname in r123_vars:
        for rl in ("R1", "R2", "R3"):
            models["%s %s" % (rl, v)] = {"rule": rl, "acc": A[accname][0]}
    if factorial:
        for accname in ("mnli", "orig", "fresh"):
            for cn in ("mnli", "bn"):
                for wn in ("mnli", "bn"):
                    models["R4 acc=%s corr=%s wrong=%s" % (accname, cn, wn)] = r4spec(accname, cn, wrongs[wn], A)
    return models


def alias(models):
    out = {}
    for name, (accname, cn, wn) in (("R4 A", ("fresh", "mnli", "mnli")), ("R4 B", ("orig", "mnli", "mnli")),
                                     ("R4-bn A", ("fresh", "bn", "bn")), ("R4-bn B", ("orig", "bn", "bn"))):
        k = "R4 acc=%s corr=%s wrong=%s" % (accname, cn, wn)
        if k in models:
            out[name] = k
    return out


def corr_summary(name, pairs_phi, pairs_tet, runs):
    rows = []
    groups = {"all runs": lambda a, b: True,
              "reference runs, 10 builds": lambda a, b: a[1] == "ref" and b[1] == "ref",
              "replica pairs (same build)": lambda a, b: a[0] == b[0],
              "same family, different build (reference)": lambda a, b: a[1] == "ref" and b[1] == "ref" and a[0] != b[0] and ss.fam(a[0]) == ss.fam(b[0]),
              "cross family (reference)": lambda a, b: a[1] == "ref" and b[1] == "ref" and ss.fam(a[0]) != ss.fam(b[0])}
    for gname, fn in groups.items():
        ks = [(a, b) for a, b in itertools.combinations(sorted(runs), 2) if fn(a, b)]
        ph = [pairs_phi[k] for k in ks if pairs_phi[k] is not None]
        tt = [pairs_tet[k] for k in ks]
        if not ks:
            continue
        rows.append({"task": name, "pairs": gname, "count": len(ks), "mean_phi": r4(sum(ph) / len(ph)), "min_phi": r4(min(ph)), "max_phi": r4(max(ph)),
                     "mean_tetrachoric": r4(sum(tt) / len(tt)), "min_tetrachoric": r4(min(tt)), "max_tetrachoric": r4(max(tt)),
                     "share_at_cap": r4(sum(1 for x in tt if x >= RHO_CAP - 1e-9) / len(tt))})
    return rows


def write_csv(name, rows):
    fields = []
    flat = []
    for r in rows:
        d = {}
        for k, v in r.items():
            if isinstance(v, list) and len(v) == 2:
                d[k + "_lo"], d[k + "_hi"] = v
            else:
                d[k] = v
        flat.append(d)
        for x in d:
            if x not in fields:
                fields.append(x)
    with open(os.path.join(OUT, PREFIX + name + ".csv"), "w", encoding="utf8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(flat)


def fci(c, p=4):
    return "n/a" if not c or c[0] is None else ("%." + str(p) + "f to %." + str(p) + "f") % (c[0], c[1])


def main():
    t0 = time.time()
    fitd = json.load(open(ca.FIT_FILE, encoding="utf8"))
    frozen = ca.FrozenFit(fitd)
    wrong_mn = {m: {int(g): v for g, v in d.items()} for m, d in fitd["wrong_label_distribution"].items()}
    orig_acc = {}
    for k, d in fitd["eval_accuracy"].items():
        m, v = k.split(":")
        for t, a in d.items():
            orig_acc[((m, v), t)] = a
    orig_gfreq = fitd["eval_gold_frequency"]
    best = "qwen2.5-14b-q4"
    fresh_runs, inventory = ca.load_fresh()
    F = ca.build_data(fresh_runs, best)
    orig_runs = {m: {v: ga.load_run(m, v) for v in ss.RUN_VARIANTS} for m in ALL_BUILDS}
    O = ca.build_data(orig_runs, best)
    ids_bn = O["ids"][BN]
    errs_bn = {mv: [0 if orig_runs[mv[0]][mv[1]]["rows"][i]["correct"] else 1 for i in ids_bn] for mv in O["all_runs"]}
    fit_bn = Fit(errs_bn)
    wrong_bn = {m: wrong_from(O["gold"][BN], labs_of(O, (m, "ref"), BN)) for m in ALL_BUILDS}
    wrong_mn_check = {m: wrong_from(O["gold"][MN], labs_of(O, (m, "ref"), MN)) for m in ALL_BUILDS}
    wrong_check = max(abs(a - b) for m in ALL_BUILDS for g in range(3) for a, b in zip(wrong_mn_check[m][g], wrong_mn[m][g]))
    O_err, moved_o, others_o = recode_phi4(O, BN)
    wrong_bn_err = dict(wrong_bn)
    wrong_bn_err[PHI4] = wrong_from(O["gold"][BN], labs_of(O_err, (PHI4, "ref"), BN))
    F_err, moved_f, others_f = recode_phi4(F, BN)
    print("fits ready", round(time.time() - t0), "s; MNLI wrong-label check max diff", wrong_check, flush=True)

    mnli_as_bn = {(mv, BN): orig_acc[(mv, MN)] for mv in set(mv for mv, _ in orig_acc)}
    A_bn = {"mnli": (mnli_as_bn, orig_gfreq[BN]), "orig": ({k: v for k, v in orig_acc.items()}, orig_gfreq[BN]), "fresh": (F["acc"], F["gfreq"][BN])}
    corrs = {"mnli": frozen, "bn": fit_bn}
    wrongs = {"mnli": wrong_mn, "bn": wrong_bn}
    wrongs_err = {"mnli": wrong_mn, "bn": wrong_bn_err}

    results = {}
    fresh_models = model_set(A_bn, wrongs, [("A", "fresh"), ("B", "orig")], True)
    for name, builds in (("with_phi4", ALL_BUILDS), ("no_phi4", NO_PHI4)):
        res = evaluate(name, builds, BN, F, fresh_models, corrs, frozen, "confirm")
        results[("fresh", name, "abstain")] = (res, fresh_models, boot(res, fresh_models, len(F["ids"][BN])))
    err_models = model_set(A_bn, wrongs_err, [("A", "fresh"), ("B", "orig")], False)
    for nm, (accname, cn, wn) in (("R4 A", ("fresh", "mnli", "mnli")), ("R4 B", ("orig", "mnli", "mnli")),
                                  ("R4-bn A", ("fresh", "bn", "bn")), ("R4-bn B", ("orig", "bn", "bn"))):
        err_models["R4 acc=%s corr=%s wrong=%s" % (accname, cn, wn)] = r4spec(accname, cn, wrongs_err[wn], A_bn)
    res = evaluate("with_phi4", ALL_BUILDS, BN, F_err, err_models, corrs, frozen, "confirm")
    results[("fresh", "with_phi4", "error")] = (res, err_models, boot(res, err_models, len(F["ids"][BN])))

    ins_models = model_set(A_bn, wrongs, [("B", "orig")], False)
    ins_models["R4 acc=orig corr=mnli wrong=mnli"] = r4spec("orig", "mnli", wrong_mn, A_bn)
    ins_models["R4 acc=orig corr=bn wrong=bn"] = r4spec("orig", "bn", wrong_bn, A_bn)
    for name, builds in (("with_phi4", ALL_BUILDS), ("no_phi4", NO_PHI4)):
        res = evaluate(name, builds, BN, O, ins_models, corrs, frozen, None)
        results[("original", name, "abstain")] = (res, ins_models, None)

    A_mn = {"fresh": (F["acc"], F["gfreq"][MN]), "orig": (orig_acc, orig_gfreq[MN])}
    mn_models = model_set(A_mn, {"mnli": wrong_mn}, [("A", "fresh"), ("B", "orig")], False)
    mn_models["R4 acc=fresh corr=mnli wrong=mnli"] = r4spec("fresh", "mnli", wrong_mn, A_mn)
    mn_models["R4 acc=orig corr=mnli wrong=mnli"] = r4spec("orig", "mnli", wrong_mn, A_mn)
    res = evaluate("with_phi4", ALL_BUILDS, MN, F, mn_models, {"mnli": frozen}, frozen, "confirm")
    results[("fresh_mnli", "with_phi4", "abstain")] = (res, mn_models, None)

    mae_rows, type_rows = [], []
    P = {}
    for (setname, roster, mode), (res, models, B) in results.items():
        pt = point(res, models)
        al = {v: k for k, v in alias(models).items()}
        P[(setname, roster, mode)] = pt
        task = MN if setname == "fresh_mnli" else BN
        for mk in models:
            mae_rows.append({"set": setname.replace("fresh_mnli", "fresh"), "task": task, "roster": roster, "phi4_parse_failures": mode,
                             "model": mk, "alias": al.get(mk, ""), "cells": pt[mk]["cells"], "mae": r4(pt[mk]["mae"]), "ci": B["mae"][mk] if B else [None, None],
                             "mae_wrong_accept": r4(pt[mk]["mae_wrong_accept"]), "mae_no_quorum": r4(pt[mk]["mae_no_quorum"])})
            for ty in TYPES:
                if ty in pt[mk]:
                    type_rows.append({"set": setname.replace("fresh_mnli", "fresh"), "task": task, "roster": roster, "phi4_parse_failures": mode,
                                      "model": mk, "alias": al.get(mk, ""), "type": ty, "cells": pt[mk][ty][1], "mae": r4(pt[mk][ty][0]),
                                      "ci": B["type"].get((mk, ty)) if B else [None, None]})

    conf = {}
    with open(os.path.join(ROOT, "results", "confirm", "confirm_mae.csv"), encoding="utf8") as fh:
        for r in csv.DictReader(fh):
            conf[(r["task"], r["variant"], r["rule"])] = float(r["mae"])
    conf_t = {}
    with open(os.path.join(ROOT, "results", "confirm", "confirm_mae_type.csv"), encoding="utf8") as fh:
        for r in csv.DictReader(fh):
            conf_t[(r["task"], r["variant"], r["rule"], r["type"])] = float(r["mae"])
    expl = json.load(open(os.path.join(ss.OUT, "exploratory_summary.json"), encoding="utf8"))

    sanity = []

    def chk(what, expected, got, tol):
        sanity.append({"check": what, "expected": expected, "got": r4(got), "match": expected is not None and abs(expected - got) <= tol})
    for v, acc in (("A", "fresh"), ("B", "orig")):
        pt = P[("fresh_mnli", "with_phi4", "abstain")]
        chk("frozen R4 variant %s on fresh mnli_en vs confirmation report" % v, conf[(MN, v, "R4")], pt["R4 acc=%s corr=mnli wrong=mnli" % acc]["mae"], 5e-5)
        for rl in ("R1", "R2", "R3"):
            chk("frozen %s variant %s on fresh mnli_en vs confirmation report" % (rl, v), conf[(MN, v, rl)], pt["%s %s" % (rl, v)]["mae"], 5e-5)
        for roster, lab in (("with_phi4", BN), ("no_phi4", BN + " (no phi4)")):
            pt = P[("fresh", roster, "abstain")]
            chk("frozen R4 variant %s on fresh %s vs confirmation report" % (v, lab), conf[(lab, v, "R4")], pt["R4 acc=%s corr=mnli wrong=mnli" % acc]["mae"], 5e-5)
            for rl in ("R1", "R2", "R3"):
                chk("frozen %s variant %s on fresh %s vs confirmation report" % (rl, v, lab), conf[(lab, v, rl)], pt["%s %s" % (rl, v)]["mae"], 5e-5)
    ex_mae = {}
    for r in expl.get("mae", []):
        ex_mae[(r.get("roster"), r.get("task"), r.get("rule"))] = r.get("mae")
    for roster in ("with_phi4", "no_phi4"):
        pt = P[("original", roster, "abstain")]
        for rl, mk in (("R1", "R1 B"), ("R2", "R2 B"), ("R3", "R3 B"), ("R4", "R4 acc=orig corr=mnli wrong=mnli")):
            chk("frozen %s in-sample on original %s, %s, vs exploratory report" % (rl, BN, roster), ex_mae.get((roster, BN, rl)), pt[mk]["mae"], 5e-5)
        sanity.append({"check": "R4-bn in-sample on original %s, %s (no earlier number exists; must be below frozen R4 in-sample)" % (BN, roster),
                       "expected": r4(pt["R4 acc=orig corr=mnli wrong=mnli"]["mae"]), "got": r4(pt["R4 acc=orig corr=bn wrong=bn"]["mae"]),
                       "match": pt["R4 acc=orig corr=bn wrong=bn"]["mae"] < pt["R4 acc=orig corr=mnli wrong=mnli"]["mae"]})
    sanity.append({"check": "MNLI wrong-label distributions recomputed from the original runs vs frozen fit file (max abs diff)", "expected": 0.0,
                   "got": wrong_check, "match": wrong_check < 1e-12})

    abl = []
    for roster in ("with_phi4", "no_phi4"):
        pt = P[("fresh", roster, "abstain")]
        B = results[("fresh", roster, "abstain")][2]
        steps = [("base: all MNLI (MNLI accuracies, MNLI correlations, MNLI wrong labels)", "mnli", "mnli", "mnli"),
                 ("(a) Bangla accuracies only (= frozen R4 variant B)", "orig", "mnli", "mnli"),
                 ("(b) Bangla correlation matrix only", "mnli", "bn", "mnli"),
                 ("(c) Bangla wrong-label distributions only", "mnli", "mnli", "bn"),
                 ("(d) all three (= R4-bn variant B)", "orig", "bn", "bn"),
                 ("(a) and (b)", "orig", "bn", "mnli"), ("(a) and (c)", "orig", "mnli", "bn"), ("(b) and (c)", "mnli", "bn", "bn"),
                 ("fresh accuracies, MNLI correlations and wrong labels (= frozen R4 variant A)", "fresh", "mnli", "mnli"),
                 ("fresh accuracies, Bangla correlation matrix", "fresh", "bn", "mnli"),
                 ("fresh accuracies, Bangla wrong-label distributions", "fresh", "mnli", "bn"),
                 ("fresh accuracies, Bangla correlations and wrong labels (= R4-bn variant A)", "fresh", "bn", "bn")]
        for lab, a, c, w in steps:
            mk = "R4 acc=%s corr=%s wrong=%s" % (a, c, w)
            row = {"roster": roster, "step": lab, "accuracies": {"mnli": "MNLI original", "orig": "Bangla original", "fresh": "Bangla fresh"}[a],
                   "correlations": {"mnli": "MNLI", "bn": "Bangla"}[c], "wrong_labels": {"mnli": "MNLI", "bn": "Bangla"}[w],
                   "mae": r4(pt[mk]["mae"]), "ci": B["mae"][mk], "mae_wrong_accept": r4(pt[mk]["mae_wrong_accept"]), "mae_no_quorum": r4(pt[mk]["mae_no_quorum"])}
            for ty in TYPES:
                row[ty] = r4(pt[mk][ty][0]) if ty in pt[mk] else None
            abl.append(row)

    ph_mn = {}
    tt_mn = {}
    runs_all = O["all_runs"]
    for a, b in itertools.combinations(sorted(runs_all), 2):
        ph_mn[(a, b)] = frozen.pphi(a, b)
        tt_mn[(a, b)] = frozen.rho(a, b)
    ph_bn = {k: fit_bn.pphi(*k) for k in ph_mn}
    tt_bn = {k: fit_bn.rho(*k) for k in ph_mn}
    cs = corr_summary("mnli_en (frozen)", ph_mn, tt_mn, runs_all) + corr_summary("xnli_bn (original eval)", ph_bn, tt_bn, runs_all)
    ref = [k for k in ph_mn if k[0][1] == "ref" and k[1][1] == "ref"]
    dphi = [ph_bn[k] - ph_mn[k] for k in ref if ph_bn[k] is not None and ph_mn[k] is not None]
    dtt = [tt_bn[k] - tt_mn[k] for k in ref]
    pair_rows = [{"run_a": "%s:%s" % k[0], "run_b": "%s:%s" % k[1], "phi_mnli": r4(ph_mn[k]), "phi_bn": r4(ph_bn[k]),
                  "tetrachoric_mnli": r4(tt_mn[k]), "tetrachoric_bn": r4(tt_bn[k])} for k in sorted(ref)]
    diff = {"reference pairs": len(ref), "mean_phi_diff_bn_minus_mnli": r4(sum(dphi) / len(dphi)), "mean_abs_phi_diff": r4(sum(map(abs, dphi)) / len(dphi)),
            "mean_tetrachoric_diff_bn_minus_mnli": r4(sum(dtt) / len(dtt)), "mean_abs_tetrachoric_diff": r4(sum(map(abs, dtt)) / len(dtt))}

    wrows = []
    for m in ALL_BUILDS:
        for tn, wd in (("mnli_en (frozen)", wrong_mn), ("xnli_bn (original eval)", wrong_bn)):
            for g in range(3):
                wrows.append({"build": m, "task": tn, "gold": ["entailment", "neutral", "contradiction"][g],
                              "first_wrong": r4(wd[m][g][0]), "second_wrong": r4(wd[m][g][1]), "parse_failure": r4(wd[m][g][2])})
    pfrows = []
    for m in ALL_BUILDS:
        row = {"build": m}
        for setname, D in (("original", O), ("fresh", F)):
            for t in (MN, BN):
                key = ((m, "ref"), t)
                v = D["votes"][key]
                errsn = sum(1 for i, x in enumerate(v) if x != D["gold"][t][i])
                row["%s_%s_parse_failure_share" % (setname, t)] = r4(sum(1 for x in v if x < 0) / len(v))
                row["%s_%s_parse_failure_share_of_errors" % (setname, t)] = r4(sum(1 for x in v if x < 0) / errsn) if errsn else None
        pfrows.append(row)

    os.makedirs(OUT, exist_ok=True)
    write_csv("mae", mae_rows)
    write_csv("mae_type", type_rows)
    write_csv("ablation", abl)
    write_csv("corr_summary", cs)
    write_csv("corr_pairs_reference", pair_rows)
    write_csv("wrong_labels", wrows)
    write_csv("parse_failures", pfrows)
    write_csv("sanity", sanity)
    summary = {"label": "exploratory", "sanity": sanity, "mae": mae_rows, "mae_type": type_rows, "ablation": abl, "corr_summary": cs, "corr_diff": diff,
               "wrong_labels": wrows, "parse_failures": pfrows,
               "phi4_recode": {"fresh_items_recoded": moved_f, "original_items_recoded": moved_o, "other_builds": others_f},
               "cholesky_shrinkage": {"%s %s %s" % k: v["lams"] for k, (v, _, _) in results.items()}}
    with open(os.path.join(OUT, PREFIX + "summary.json"), "w", encoding="utf8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
    md = report(summary, conf, conf_t, P, results)
    with open(os.path.join(OUT, PREFIX + "report.md"), "w", encoding="utf8", newline="\n") as fh:
        fh.write(md)
    print_summary(summary, P)
    print("elapsed %.0f s" % (time.time() - t0), flush=True)


def get(rows, **kw):
    for r in rows:
        if all(r.get(k) == v for k, v in kw.items()):
            return r
    return None


def report(S, conf, conf_t, P, results):
    md = ["# Exploratory Bangla recalibration", "",
          "Exploratory. Designed after the confirmation study showed the frozen R4 failing on fresh Bangla (MAE 0.068 and 0.070 with phi4, 0.090 and 0.092 without, variants A and B). The fresh Bangla items had already been seen once by the frozen rule, so no number below is a clean out-of-sample test. Notes: config/exploratory_notes_bangla.md. Code: harness/r4_bangla.py (a copy of the R4 code; the frozen harness/exploratory_sizing.py and results/run_meta/r4_fit_mnli.json are read, not changed).", "",
          "Same grid, composition types, member sets (126 cap, seed 2027), Monte Carlo seeds (confirmation study seeds), M = 2000 draws, metric (MAE of P(wrong accept) and P(no quorum) pooled over the pre-registered grid cells) and bootstrap (1000 item resamples, seed 2027, empirical side only) as the confirmation study.", "",
          "R4-bn: the R4 Gaussian copula with the tetrachoric error-correlation matrix and each build's wrong-label distribution fitted on the original Bangla eval items only (1000 items, all 67 original runs for correlations, reference runs for wrong labels). Variant A uses per-build accuracies from the fresh Bangla items, variant B the original Bangla eval accuracies. Gold label frequencies follow the accuracy source.", "",
          "## Sanity checks (exploratory)", "", "| Check | Expected | Got | Match |", "|---|---|---|---|"]
    for r in S["sanity"]:
        md.append("| %s | %s | %s | %s |" % (r["check"], "n/a" if r["expected"] is None else r["expected"], r["got"], "yes" if r["match"] else "no"))
    md += ["", "## R4-bn on fresh Bangla beside R1 to R4 (exploratory)", "",
           "Parse failures as abstentions (as in the confirmation study). R1 to R4 are recomputed here and agree with the confirmation report (see sanity checks).", "",
           "| Roster | Model | MAE A (95% CI) | MAE B (95% CI) | Wrong accept A / B | No quorum A / B | At most 0.05 in A and B | Below R1 in A and B |", "|---|---|---|---|---|---|---|---|"]
    for roster in ("with_phi4", "no_phi4"):
        rows = [r for r in S["mae"] if r["set"] == "fresh" and r["task"] == BN and r["roster"] == roster and r["phi4_parse_failures"] == "abstain"]
        by = {(r["alias"] or r["model"]): r for r in rows}
        for nm in ("R1", "R2", "R3", "R4", "R4-bn"):
            a = by["%s A" % nm]
            b = by["%s B" % nm]
            le = a["mae"] <= LIMIT and b["mae"] <= LIMIT
            below = "n/a" if nm == "R1" else ("yes" if a["mae"] < by["R1 A"]["mae"] and b["mae"] < by["R1 B"]["mae"] else "no")
            md.append("| %s | %s | %.4f (%s) | %.4f (%s) | %.4f / %.4f | %.4f / %.4f | %s | %s |" % (
                roster, nm, a["mae"], fci(a["ci"]), b["mae"], fci(b["ci"]), a["mae_wrong_accept"], b["mae_wrong_accept"],
                a["mae_no_quorum"], b["mae_no_quorum"], "yes" if le else "no", below))
    md += ["", "### Per composition type (exploratory, fresh Bangla, parse failures as abstentions)", ""]
    for v in ("A", "B"):
        md += ["Variant %s:" % v, "", "| Roster | Type | Cells | R1 | R2 | R3 | R4 | R4-bn |", "|---|---|---|---|---|---|---|---|"]
        for roster in ("with_phi4", "no_phi4"):
            rows = [r for r in S["mae_type"] if r["set"] == "fresh" and r["task"] == BN and r["roster"] == roster and r["phi4_parse_failures"] == "abstain"]
            by = {((r["alias"] or r["model"]), r["type"]): r for r in rows}
            for ty in TYPES:
                if ("R1 %s" % v, ty) not in by:
                    continue
                md.append("| %s | %s | %d | %s |" % (roster, ty, by[("R1 %s" % v, ty)]["cells"],
                                                    " | ".join("%.4f (%s)" % (by[("%s %s" % (nm, v), ty)]["mae"], fci(by[("%s %s" % (nm, v), ty)]["ci"], 3)) for nm in ("R1", "R2", "R3", "R4", "R4-bn"))))
        md.append("")
    md += ["## Ablation from the frozen R4 (exploratory, fresh Bangla)", "",
           "Each row swaps fitted components from MNLI to the original Bangla eval items. As pre-registered, the frozen R4 already took per-build accuracies from the task being predicted (variant B: original Bangla eval accuracies; variant A: fresh accuracies), so the base row with MNLI accuracies is a reference point not used in the confirmation study, and step (a) equals frozen R4 variant B. All rows use common random numbers.", "",
           "| Roster | Step | Accuracies | Correlations | Wrong labels | MAE (95% CI) | Wrong accept | No quorum | Replicas | Same family | Cross family | Mixed |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in S["ablation"]:
        md.append("| %s | %s | %s | %s | %s | %.4f (%s) | %.4f | %.4f | %s |" % (r["roster"], r["step"], r["accuracies"], r["correlations"], r["wrong_labels"], r["mae"], fci(r["ci"]),
                                                                       r["mae_wrong_accept"], r["mae_no_quorum"], " | ".join("n/a" if r[ty] is None else "%.4f" % r[ty] for ty in TYPES)))
    md += ["", "## Diagnostics (exploratory)", "", "### Error-correlation matrices", "",
           "Pairwise phi and tetrachoric correlation of the error indicators (MNLI from the frozen fit file; Bangla from the original Bangla eval items, same code). Tetrachoric values are capped at 0.999.", "",
           "| Task | Pairs | Count | Mean phi | Phi range | Mean tetrachoric | Tetrachoric range | Share at cap |", "|---|---|---|---|---|---|---|---|"]
    for r in S["corr_summary"]:
        md.append("| %s | %s | %d | %.4f | %.4f to %.4f | %.4f | %.4f to %.4f | %.4f |" % (r["task"], r["pairs"], r["count"], r["mean_phi"], r["min_phi"], r["max_phi"],
                                                                              r["mean_tetrachoric"], r["min_tetrachoric"], r["max_tetrachoric"], r["share_at_cap"]))
    d = S["corr_diff"]
    md += ["", "Reference pairs (%d): mean phi difference Bangla minus MNLI %.4f (mean absolute %.4f); mean tetrachoric difference %.4f (mean absolute %.4f). Per-pair values in %scorr_pairs_reference.csv." % (
        d["reference pairs"], d["mean_phi_diff_bn_minus_mnli"], d["mean_abs_phi_diff"], d["mean_tetrachoric_diff_bn_minus_mnli"], d["mean_abs_tetrachoric_diff"], PREFIX), "",
        "### Wrong-label distributions (reference runs)", "",
        "Share of each build's errors, per gold label, that go to the first wrong label in letter order (A, B, C), the second, or a parse failure. Smoothed with 0.5 per cell as in the frozen fit.", "",
        "| Build | Gold | MNLI first / second / parse failure | Bangla first / second / parse failure |", "|---|---|---|---|"]
    for m in ALL_BUILDS:
        for g in ("entailment", "neutral", "contradiction"):
            a = get(S["wrong_labels"], build=m, task="mnli_en (frozen)", gold=g)
            b = get(S["wrong_labels"], build=m, task="xnli_bn (original eval)", gold=g)
            md.append("| %s | %s | %.3f / %.3f / %.3f | %.3f / %.3f / %.3f |" % (m, g, a["first_wrong"], a["second_wrong"], a["parse_failure"], b["first_wrong"], b["second_wrong"], b["parse_failure"]))
    md += ["", "### Parse failures (reference runs)", "", "| Build | MNLI original | Bangla original | Bangla original, share of errors | MNLI fresh | Bangla fresh | Bangla fresh, share of errors |", "|---|---|---|---|---|---|---|"]
    for r in S["parse_failures"]:
        def f(x):
            return "n/a" if x is None else "%.3f" % x
        md.append("| %s | %s | %s | %s | %s | %s | %s |" % (r["build"], f(r["original_mnli_en_parse_failure_share"]), f(r["original_xnli_bn_parse_failure_share"]),
                                                          f(r["original_xnli_bn_parse_failure_share_of_errors"]), f(r["fresh_mnli_en_parse_failure_share"]),
                                                          f(r["fresh_xnli_bn_parse_failure_share"]), f(r["fresh_xnli_bn_parse_failure_share_of_errors"])))
    rc = S["phi4_recode"]
    md += ["", "## phi4 parse failures as abstentions and as errors (exploratory, fresh Bangla, with phi4)", "",
           "As errors: each phi4 parse failure becomes a vote for the wrong label with the most votes among the other %d reference builds on that item (ties by letter order C, A, B), the worst case used in analysis v3. %d fresh and %d original Bangla phi4 answers were recoded. Accuracies and correlations are unchanged (a parse failure already counted as an error); the R4-bn phi4 wrong-label distribution is refitted from the recoded original answers; the frozen R4 keeps its frozen MNLI distribution." % (rc["other_builds"], rc["fresh_items_recoded"], rc["original_items_recoded"]), "",
           "| Model | Abstentions A | Abstentions B | Errors A (95% CI) | Errors B (95% CI) |", "|---|---|---|---|---|"]
    ab = {(r["alias"] or r["model"]): r for r in S["mae"] if r["set"] == "fresh" and r["task"] == BN and r["roster"] == "with_phi4" and r["phi4_parse_failures"] == "abstain"}
    er = {(r["alias"] or r["model"]): r for r in S["mae"] if r["set"] == "fresh" and r["task"] == BN and r["roster"] == "with_phi4" and r["phi4_parse_failures"] == "error"}
    for nm in ("R1", "R2", "R3", "R4", "R4-bn"):
        md.append("| %s | %.4f | %.4f | %.4f (%s) | %.4f (%s) |" % (nm, ab["%s A" % nm]["mae"], ab["%s B" % nm]["mae"], er["%s A" % nm]["mae"], fci(er["%s A" % nm]["ci"]),
                                                               er["%s B" % nm]["mae"], fci(er["%s B" % nm]["ci"])))
    md += ["", "## In-sample fit on the original Bangla eval items (exploratory)", "", "| Roster | R1 | R2 | R3 | R4 frozen | R4-bn |", "|---|---|---|---|---|---|"]
    for roster in ("with_phi4", "no_phi4"):
        pt = P[("original", roster, "abstain")]
        md.append("| %s | %.4f | %.4f | %.4f | %.4f | %.4f |" % (roster, pt["R1 B"]["mae"], pt["R2 B"]["mae"], pt["R3 B"]["mae"],
                                                          pt["R4 acc=orig corr=mnli wrong=mnli"]["mae"], pt["R4 acc=orig corr=bn wrong=bn"]["mae"]))
    md += ["", "## Summary (exploratory)", ""] + summary_lines(S) + ["", "All results are reported, including failures. Every section is exploratory.", ""]
    return "\n".join(md)


def summary_lines(S):
    out = []
    for roster in ("with_phi4", "no_phi4"):
        base = next(r for r in S["ablation"] if r["roster"] == roster and r["step"].startswith("(a) Bangla"))
        b_ = next(r for r in S["ablation"] if r["roster"] == roster and r["step"] == "(a) and (b)")
        c_ = next(r for r in S["ablation"] if r["roster"] == roster and r["step"] == "(a) and (c)")
        d_ = next(r for r in S["ablation"] if r["roster"] == roster and r["step"].startswith("(d)"))
        fa = next(r for r in S["ablation"] if r["roster"] == roster and r["step"].startswith("fresh accuracies, Bangla correlations"))
        fz = next(r for r in S["ablation"] if r["roster"] == roster and r["step"].startswith("fresh accuracies, MNLI"))
        out.append("- %s: from frozen R4 variant B (%.4f), Bangla correlations alone give %.4f, Bangla wrong labels alone give %.4f, both give %.4f (R4-bn B). Variant A: frozen %.4f, R4-bn %.4f. R4-bn %s 0.05 in both variants." % (
            roster, base["mae"], b_["mae"], c_["mae"], d_["mae"], fz["mae"], fa["mae"], "reaches" if max(d_["mae"], fa["mae"]) <= LIMIT else "does not reach"))
    return out


def print_summary(S, P):
    print("EXPLORATORY SUMMARY", flush=True)
    for r in S["sanity"]:
        print("sanity", "ok" if r["match"] else "MISMATCH", r["check"], r["expected"], r["got"], flush=True)
    for line in summary_lines(S):
        print(line, flush=True)


if __name__ == "__main__":
    main()
