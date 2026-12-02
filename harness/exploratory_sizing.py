import csv
import itertools
import json
import math
import os
import random
import statistics
from collections import Counter
from operator import mul

import grid_analysis as ga
import sizing_study as ss

OUT = ss.OUT
PHI4 = "phi4-14b-q4"
ALL_BUILDS = list(ss.BUILDS)
ROSTERS = [("with_phi4", ALL_BUILDS, ga.TASKS), ("no_phi4", [b for b in ALL_BUILDS if b != PHI4], ["xnli_bn"])]
TYPES = ss.TYPES
RC_N = [3, 5, 7, 9]
RC_F = [0, 1]
COVS = [0.5, 0.7, 0.9]
AGREE_N = [3, 5]
M = 2000
RHO_CAP = 0.999
BOOT = ss.BOOT
SEED = ss.SEED
ND = statistics.NormalDist()
RULES = ["R1", "R2", "R3", "R4"]
LETTER_ORDER = ss.LETTER_ORDER
DEV_SUFFIX = "__llamacpp__gpu__c1x8192__r0__cache-prefix__v4__nli-itemfirst-v1-p2"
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


def load():
    runs = {m: {v: ga.load_run(m, v) for v in ss.RUN_VARIANTS} for m in ALL_BUILDS}
    all_runs = [(m, v) for m in ALL_BUILDS for v in ss.RUN_VARIANTS if runs[m][v] is not None]
    ids = {t: ga.ids_for(t, [runs[m][v] for m, v in all_runs]) for t in ga.TASKS}
    gold = {t: [ga.CODE[runs[ALL_BUILDS[0]]["ref"]["rows"][i]["gold"]] for i in ids[t]] for t in ga.TASKS}
    votes, acc, errs = {}, {}, {}
    for mv in all_runs:
        rows = runs[mv[0]][mv[1]]["rows"]
        for t in ga.TASKS:
            lab = [ga.label(rows[i]) for i in ids[t]]
            votes[(mv, t)] = [x if x < ga.PF else -1 for x in lab]
            acc[(mv, t)] = sum(1 for i in ids[t] if rows[i]["correct"]) / len(ids[t])
        errs[mv] = [ga.err(rows[i]) for i in ids[ss.FIT]]
    dev = {}
    for m in ALL_BUILDS:
        rows = [json.loads(l) for l in open(os.path.join(ga.DEV_RUNS, m + DEV_SUFFIX + ".jsonl"), encoding="utf8")]
        dev[m] = {t: sum(1 for r in rows if r["task"] == t and r["correct"]) / sum(1 for r in rows if r["task"] == t) for t in ga.TASKS}
    wrong = {}
    for m in ALL_BUILDS:
        rows = runs[m]["ref"]["rows"]
        wrong[m] = {}
        for g in range(3):
            w = [l for l in LETTER_ORDER if l != g]
            c = [0.5, 0.5, 0.5]
            for i in ids[ss.FIT]:
                r = rows[i]
                if ga.CODE[r["gold"]] != g or r["correct"]:
                    continue
                lab = ga.label(r)
                c[2 if lab == ga.PF else w.index(lab)] += 1
            s = sum(c)
            wrong[m][g] = [x / s for x in c]
    base = {}
    for m in ALL_BUILDS:
        rows = runs[m]["ref"]["rows"]
        base[m] = {t: [(ga.top_letter_prob(rows[i]), 1 if rows[i]["correct"] else 0) for i in ids[t]] for t in ga.TASKS}
    gfreq = {t: [gold[t].count(g) / len(gold[t]) for g in range(3)] for t in ga.TASKS}
    return runs, all_runs, ids, gold, votes, acc, errs, dev, wrong, base, gfreq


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


def simulate(sub, tasks, acc, wrong, gfreq, fit, seed):
    h = len(sub)
    R = [[1.0 if i == j else fit.rho(sub[i], sub[j]) for j in range(h)] for i in range(h)]
    L, lam = chol(R)
    rng = random.Random(seed)
    X, U = [], []
    for _ in range(M):
        z = [rng.gauss(0, 1) for _ in range(h)]
        y = [rng.gauss(0, 1) for _ in range(h)]
        X.append([sum(L[i][k] * z[k] for k in range(i + 1)) for i in range(h)])
        U.append([ND.cdf(sum(L[i][k] * y[k] for k in range(i + 1))) for i in range(h)])
    out = {}
    for t in tasks:
        th = [ND.inv_cdf(min(max(1 - acc[(mv, t)], 1e-6), 1 - 1e-6)) for mv in sub]
        grng = random.Random("%s|gold|%s" % (seed, t))
        golds = [grng.choices(range(3), weights=gfreq[t])[0] for _ in range(M)]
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
        out[t] = {k: v / M for k, v in cnt.items()}
    return out, lam


def hull_value(points, c):
    pts = sorted(set(points + [(0.0, 0.0)]))
    if c > max(p[0] for p in pts) + 1e-12:
        return None
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= 0:
            hull.pop()
        hull.append(p)
    for a, b in zip(hull, hull[1:]):
        if a[0] <= c <= b[0]:
            ca = a[1] + (b[1] - a[1]) * (c - a[0]) / (b[0] - a[0]) if b[0] > a[0] else max(a[1], b[1])
            return ca / c
    return None


def baseline_sel(pairs, w, c):
    order = sorted(range(len(pairs)), key=lambda i: -(pairs[i][0] if pairs[i][0] is not None else -1))
    total = sum(w)
    need = c * total
    got = ok = 0.0
    for i in order:
        if got >= need:
            break
        take = min(w[i], need - got)
        got += take
        ok += take * pairs[i][1]
    return ok / got if got else None


def run_roster(name, builds, tasks, D, fit):
    runs, all_runs, ids, gold, votes, acc, errs, dev, wrong, base, gfreq = D
    ss.BUILDS = builds
    P = ss.pools(runs)
    grid = ss.cells()
    vec, emp, pred, agree, lams = {}, {}, {}, [], []
    for ty in TYPES:
        for h in range(2, 10):
            subs = P[(ty, h)]["subsets"]
            need = [(n, q, f) for n, q, f in grid if n - f == h]
            if not subs or not need:
                continue
            sims = []
            for k, s in enumerate(subs):
                sim, lam = simulate(list(s), tasks, acc, wrong, gfreq, fit, "%s|%s|%d|%d|%d" % (name, ty, h, k, SEED))
                sims.append(sim)
                lams.append(lam)
            for t in tasks:
                N = len(ids[t])
                tv = {mv: votes[(mv, t)] for mv in all_runs}
                per_item = [Counter() for _ in range(N)]
                for s in subs:
                    for i in range(N):
                        per_item[i][ss.rel_counts(s, tv, gold[t], i)] += 1
                S = len(subs)
                info = []
                for s in subs:
                    ps = [acc[(mv, t)] for mv in s]
                    pb = sum(ps) / len(ps)
                    ph = fit.phibar(s)
                    info.append((ss.dist_hetero(ps), pb, ph, ss.dist_bb(h, pb, max(0.0, ph))))
                for n, q, f in need:
                    ca, wa, nq = [0.0] * N, [0.0] * N, [0.0] * N
                    for i in range(N):
                        for (x, y, z), c in per_item[i].items():
                            o = ss.outcome(x, y, z, f, q)
                            (ca, wa, nq)[o][i] += c / S
                    key = (ty, t, n, q, f)
                    vec[key] = (ca, wa, nq)
                    emp[key] = (sum(ca) / N, sum(wa) / N, sum(nq) / N)
                    r = {rule: [0.0, 0.0, 0.0] for rule in RULES}
                    for (d1, pb, ph, d3), sim in zip(info, sims):
                        ne = max(1, int(math.floor(n / (1 + (n - 1) * ph) + 0.5)))
                        q2 = math.ceil(q * ne / n)
                        h2 = max(ne - f, 0)
                        for rule, o in (("R1", ss.eval_dist(d1, f, q)), ("R2", ss.eval_dist(ss.dist_hetero([pb] * h2), f, q2)),
                                        ("R3", ss.eval_dist(d3, f, q)), ("R4", ss.eval_dist(sim[t], f, q))):
                            for j in range(3):
                                r[rule][j] += o[j] / S
                    pred[key] = {k: (v[1], v[2]) for k, v in r.items()}
                if h in AGREE_N:
                    a_n = a_ok = d_n = d_ok = 0
                    per = [[0.0, 0.0, 0.0, 0.0] for _ in range(N)]
                    for s in subs:
                        order = sorted(range(h), key=lambda j: (-dev[s[j][0]][t], j))
                        for i in range(N):
                            vs = [tv[s[j]][i] for j in order]
                            if vs[0] >= 0 and all(v == vs[0] for v in vs):
                                per[i][0] += 1 / S
                                per[i][1] += (vs[0] == gold[t][i]) / S
                                continue
                            c = [0, 0, 0]
                            for v in vs:
                                if v >= 0:
                                    c[v] += 1
                            mx = max(c)
                            win = None if mx == 0 else next(v for v in vs if v >= 0 and c[v] == mx)
                            per[i][2] += 1 / S
                            per[i][3] += (win == gold[t][i]) / S
                    agree.append({"roster": name, "type": ty, "task": t, "n": h, "subsets": S, "per": per})
            print(name, ty, h, flush=True)
    return {"vec": vec, "emp": emp, "pred": pred, "agree": agree, "shrink": lams, "pools": P}


def weights(rng, N):
    w = [0] * N
    for j in rng.choices(range(N), k=N):
        w[j] += 1
    return w


def analyze(name, tasks, res, D):
    runs, all_runs, ids, gold, votes, acc, errs, dev, wrong, base, gfreq = D
    builds = ss.BUILDS
    out = {"rc": [], "matched": [], "baseline": [], "agree": [], "mae": [], "mae_type": [], "n5": []}
    for t in tasks:
        N = len(ids[t])
        best = max(builds, key=lambda m: (dev[m][t], -builds.index(m)))
        rc_keys = [k for k in res["vec"] if k[1] == t and k[2] in RC_N and k[4] in RC_F]
        grid_keys = [k for k in res["vec"] if k[1] == t]
        rng = random.Random(SEED)
        smp = {k: [] for k in rc_keys}
        msmp = {(ty, f, c): [] for ty in TYPES for f in RC_F for c in COVS}
        bsmp = {c: [] for c in COVS}
        mae_s = {rule: [] for rule in RULES}
        mae_ts = {(rule, ty): [] for rule in RULES for ty in TYPES}
        asmp = {id(a): ([], []) for a in res["agree"] if a["task"] == t}
        for _ in range(BOOT):
            w = weights(rng, N)
            pts = {}
            for k in grid_keys:
                ca, wa, nq = (sum(map(mul, w, v)) / N for v in res["vec"][k])
                if k in smp:
                    cov = 1 - nq
                    smp[k].append((cov, ca / cov if cov > 0 else None, wa))
                    pts.setdefault((k[0], k[4]), []).append((cov, ca))
                for rule in RULES:
                    pw, pn = res["pred"][k][rule]
                    e = abs(pw - wa) + abs(pn - nq)
                    mae_s[rule].append((e, 2))
                    mae_ts[(rule, k[0])].append((e, 2))
            for (ty, f), p in pts.items():
                for c in COVS:
                    msmp[(ty, f, c)].append(hull_value(p, c))
            for c in COVS:
                bsmp[c].append(baseline_sel(base[best][t], w, c))
            for a in res["agree"]:
                if a["task"] != t:
                    continue
                s = [sum(w[i] * a["per"][i][j] for i in range(N)) for j in range(4)]
                asmp[id(a)][0].append(s[1] / s[0] if s[0] else None)
                asmp[id(a)][1].append(s[3] / s[2] if s[2] else None)
            for rule in RULES:
                tot = mae_s[rule][-len(grid_keys):]
                mae_s[rule] = mae_s[rule][:-len(grid_keys)] + [sum(e for e, _ in tot) / (2 * len(tot))]
                for ty in TYPES:
                    kt = [k for k in grid_keys if k[0] == ty]
                    if kt:
                        tt = mae_ts[(rule, ty)][-len(kt):]
                        mae_ts[(rule, ty)] = mae_ts[(rule, ty)][:-len(kt)] + [sum(e for e, _ in tt) / (2 * len(tt))]

        def ci(xs):
            xs = [x for x in xs if x is not None]
            return [r4(quant(xs, 0.025)), r4(quant(xs, 0.975))] if xs else [None, None]
        for k in sorted(rc_keys, key=lambda k: (TYPES.index(k[0]), k[4], k[2], k[3])):
            ca, wa, nq = res["emp"][k]
            cov = 1 - nq
            row = {"roster": name, "task": t, "type": k[0], "n": k[2], "q": k[3], "f": k[4],
                   "coverage": r4(cov), "coverage_ci": ci([x[0] for x in smp[k]]),
                   "selective_accuracy": r4(ca / cov) if cov > 0 else None, "selective_accuracy_ci": ci([x[1] for x in smp[k]]),
                   "wrong_accept": r4(wa), "wrong_accept_ci": ci([x[2] for x in smp[k]])}
            out["rc"].append(row)
            if k[2] == 5 and k[3] in (4, 5):
                out["n5"].append(row)
        for ty in TYPES:
            for f in RC_F:
                p = [(1 - res["emp"][k][2], res["emp"][k][0]) for k in rc_keys if k[0] == ty and k[4] == f]
                if not p:
                    continue
                for c in COVS:
                    v = hull_value(p, c)
                    out["matched"].append({"roster": name, "task": t, "type": ty, "f": f, "coverage": c,
                                           "selective_accuracy": r4(v), "ci": ci(msmp[(ty, f, c)]),
                                           "max_coverage": r4(max(x[0] for x in p))})
        allw = [1] * N
        for c in COVS:
            out["baseline"].append({"roster": name, "task": t, "build": best, "coverage": c,
                                    "selective_accuracy": r4(baseline_sel(base[best][t], allw, c)), "ci": ci(bsmp[c]),
                                    "full_accuracy": r4(sum(x[1] for x in base[best][t]) / N)})
        for a in res["agree"]:
            if a["task"] != t:
                continue
            s = [sum(a["per"][i][j] for i in range(N)) for j in range(4)]
            out["agree"].append({"roster": name, "task": t, "type": a["type"], "n": a["n"], "subsets": a["subsets"],
                                 "share_all_agree": r4(s[0] / N), "acc_all_agree": r4(s[1] / s[0]) if s[0] else None,
                                 "acc_all_agree_ci": ci(asmp[id(a)][0]),
                                 "acc_not_all_agree": r4(s[3] / s[2]) if s[2] else None, "acc_not_all_agree_ci": ci(asmp[id(a)][1])})
        for rule in RULES:
            ew = [abs(res["pred"][k][rule][0] - res["emp"][k][1]) for k in grid_keys]
            en = [abs(res["pred"][k][rule][1] - res["emp"][k][2]) for k in grid_keys]
            out["mae"].append({"roster": name, "task": t, "role": "fit" if t == ss.FIT else "test", "rule": rule, "cells": len(grid_keys),
                               "mae": r4(sum(ew + en) / (2 * len(ew))), "ci": ci(mae_s[rule]),
                               "mae_wrong_accept": r4(sum(ew) / len(ew)), "mae_no_quorum": r4(sum(en) / len(en))})
            for ty in TYPES:
                kt = [k for k in grid_keys if k[0] == ty]
                if not kt:
                    continue
                e = [abs(res["pred"][k][rule][0] - res["emp"][k][1]) + abs(res["pred"][k][rule][1] - res["emp"][k][2]) for k in kt]
                out["mae_type"].append({"roster": name, "task": t, "rule": rule, "type": ty, "cells": len(kt),
                                        "mae": r4(sum(e) / (2 * len(e))), "ci": ci(mae_ts[(rule, ty)])})
        print("analyzed", name, t, flush=True)
    return out


def flat(rows):
    out = []
    for r in rows:
        d = {}
        for k, v in r.items():
            if isinstance(v, list) and len(v) == 2:
                d[k + "_lo"], d[k + "_hi"] = v
            else:
                d[k] = v
        out.append(d)
    return out


def fmt(x):
    return "n/a" if x is None else "%.3f" % x


def fci(c):
    return "n/a" if c is None or c[0] is None else "%.3f to %.3f" % (c[0], c[1])


def label(name, t):
    return t if name == "with_phi4" else "%s (no phi4)" % t


def report(T, meta):
    md = ["# Exploratory analysis: risk-coverage, agreement and R4", "",
          "EXPLORATORY. Everything in this report was designed after seeing the sizing results (config/exploratory_notes.md). None of it is pre-registered, and none of it changes the pre-registered verdicts in results/sizing/sizing_report.md.", "",
          "Data, composition types, member sets (126-subset cap, seed 2027) and the adversary rule are those of the sizing study. Bangla is reported with phi4 (sizing roster, 10 builds) and without phi4 (9 builds, member sets redrawn with the same rules). English tasks use the sizing roster.", "",
          "## 1. Risk-coverage of quorum (exploratory)", "",
          "Coverage: P(quorum reached). Selective accuracy: P(correct given quorum). Wrong accept: P(wrong label reaches quorum). 95% CIs from 1000 item bootstrap resamples, seed 2027.", "",
          "| Task | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |", "|---|---|---|---|---|---|---|---|"]
    for r in T["rc"]:
        md.append("| %s | %s | %d | %d | %d | %s (%s) | %s (%s) | %s (%s) |" % (
            label(r["roster"], r["task"]), r["type"], r["f"], r["n"], r["q"], fmt(r["coverage"]), fci(r["coverage_ci"]),
            fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"]), fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"])))
    md += ["", "### Matched coverage (exploratory)", "",
           "Selective accuracy at coverage 0.5, 0.7 and 0.9, read from the upper concave hull of (coverage, P(correct accept)) over the (n, q) cells of the type with n in 3, 5, 7, 9; points between cells are mixtures of two configurations. n/a: no cell of the type reaches that coverage. Baseline: the single build with the highest dev accuracy on the task, accepting its items in decreasing order of Block A top-letter probability until the coverage is reached.", "",
           "| Task | f | Type | Max coverage | Sel. acc at 0.5 | at 0.7 | at 0.9 |", "|---|---|---|---|---|---|---|"]
    for key in sorted({(r["roster"], r["task"], r["f"], r["type"]) for r in T["matched"]}, key=lambda k: (k[0] != "with_phi4", ga.TASKS.index(k[1]), k[2], TYPES.index(k[3]))):
        rs = {r["coverage"]: r for r in T["matched"] if (r["roster"], r["task"], r["f"], r["type"]) == key}
        md.append("| %s | %d | %s | %s | %s |" % (label(key[0], key[1]), key[2], key[3], fmt(rs[0.5]["max_coverage"]),
                                                " | ".join("%s (%s)" % (fmt(rs[c]["selective_accuracy"]), fci(rs[c]["ci"])) for c in COVS)))
    for r in sorted({(b["roster"], b["task"]) for b in T["baseline"]}, key=lambda k: (k[0] != "with_phi4", ga.TASKS.index(k[1]))):
        bs = {b["coverage"]: b for b in T["baseline"] if (b["roster"], b["task"]) == r}
        md.append("| %s | any | baseline %s (full acc %.3f) | 1.000 | %s |" % (label(*r), bs[0.5]["build"], bs[0.5]["full_accuracy"],
                                                                         " | ".join("%s (%s)" % (fmt(bs[c]["selective_accuracy"]), fci(bs[c]["ci"])) for c in COVS)))
    md += ["", "## 2. Is agreement informative (exploratory)", "",
           "Honest members only (f = 0). All agree: every member gives the same label, no abstentions. Otherwise the committee answer is the plurality with ties broken by the member with the highest dev accuracy (replicas of one build in member order). Averages over the member sets of the type.", "",
           "| Task | Type | n | Sets | Share all agree | Acc when all agree (95% CI) | Acc otherwise (95% CI) |", "|---|---|---|---|---|---|---|"]
    for r in T["agree"]:
        md.append("| %s | %s | %d | %d | %s | %s (%s) | %s (%s) |" % (label(r["roster"], r["task"]), r["type"], r["n"], r["subsets"], fmt(r["share_all_agree"]),
                                                             fmt(r["acc_all_agree"]), fci(r["acc_all_agree_ci"]), fmt(r["acc_not_all_agree"]), fci(r["acc_not_all_agree_ci"])))
    md += ["", "## 3. R4, exploratory sizing rule", "",
           "R4 was designed after the results. It is not one of the pre-registered candidate rules, so the pre-registered statement that no rule is usable stands.", "",
           "R4: each honest member keeps its own accuracy on the predicted task. Errors follow a Gaussian copula: member j errs when its latent normal falls below the quantile of its error rate, and the latent correlation of each member pair is the tetrachoric correlation of the two error indicators on MNLI (capped at %.3f). When the matrix is not positive definite it is shrunk toward the identity (largest shrink used: %.2f). A member that errs picks the first wrong label, the second wrong label or a parse failure (abstention) from its build's Block A MNLI distribution given the gold label; the choice uses a second latent normal vector with the same correlation matrix, so correlated members tend to pick the same wrong label. Gold labels are drawn from the task's label frequencies. %d Monte Carlo draws per member set, then the pre-registered adversary rule. Fitted on MNLI: the correlations and the wrong-label distributions. SNLI and Bangla are test sets." % (RHO_CAP, meta["max_shrink"], M), "",
           "Same grid and metric as the sizing study: MAE of P(wrong accept) and P(no quorum) over every grid cell with data, bootstrap CI over items for the empirical side.", "",
           "| Task | Role | Rule | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |", "|---|---|---|---|---|---|---|"]
    for r in T["mae"]:
        md.append("| %s | %s | %s | %d | %.4f (%s) | %.4f | %.4f |" % (label(r["roster"], r["task"]), r["role"], r["rule"], r["cells"], r["mae"], fci(r["ci"]),
                                                                r["mae_wrong_accept"], r["mae_no_quorum"]))
    md += ["", "| Task | Type | Cells | R1 | R2 | R3 | R4 |", "|---|---|---|---|---|---|---|"]
    by = {(r["roster"], r["task"], r["type"], r["rule"]): r for r in T["mae_type"]}
    for name, t in sorted({(r["roster"], r["task"]) for r in T["mae_type"]}, key=lambda k: (k[0] != "with_phi4", ga.TASKS.index(k[1]))):
        for ty in TYPES:
            if (name, t, ty, "R1") not in by:
                continue
            md.append("| %s | %s | %d | %s |" % (label(name, t), ty, by[(name, t, ty, "R1")]["cells"],
                                               " | ".join("%.4f" % by[(name, t, ty, rl)]["mae"] for rl in RULES)))
    md += ["", "## 4. n = 5 with q = 4 and q = 5 (exploratory)", "",
           "| Task | Type | f | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |", "|---|---|---|---|---|---|---|"]
    for r in T["n5"]:
        md.append("| %s | %s | %d | %d | %s (%s) | %s (%s) | %s (%s) |" % (label(r["roster"], r["task"]), r["type"], r["f"], r["q"], fmt(r["coverage"]), fci(r["coverage_ci"]),
                                                                fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"]), fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"])))
    md += ["", "Cross-family n = 5 with f = 0 uses one build from each of the 5 families; same-family has no n = 5 committee at f = 0. Without phi4, cross-family has 4 families and no n = 5 committee at f = 0.", ""]
    return "\n".join(md)


def main():
    D = load()
    fit = Fit(D[6])
    T = {k: [] for k in ("rc", "matched", "baseline", "agree", "mae", "mae_type", "n5")}
    shrink = []
    for name, builds, tasks in ROSTERS:
        res = run_roster(name, builds, tasks, D, fit)
        shrink += res["shrink"]
        out = analyze(name, tasks, res, D)
        for k in T:
            T[k] += out[k]
    meta = {"max_shrink": max(shrink), "shrunk_sets": sum(1 for x in shrink if x > 0), "member_sets": len(shrink)}
    os.makedirs(OUT, exist_ok=True)
    names = {"rc": "exploratory_risk_coverage", "matched": "exploratory_matched_coverage", "baseline": "exploratory_baseline",
             "agree": "exploratory_agreement", "mae": "exploratory_r4_mae", "mae_type": "exploratory_r4_mae_by_type", "n5": "exploratory_n5"}
    for k, fn in names.items():
        rows = flat(T[k])
        with open(os.path.join(OUT, fn + ".csv"), "w", encoding="utf8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(OUT, "exploratory_summary.json"), "w", encoding="utf8") as fh:
        json.dump({"label": "exploratory", "meta": meta, **T}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "exploratory_report.md"), "w", encoding="utf8", newline="\n") as fh:
        fh.write(report(T, meta))
    print("written", meta, flush=True)


if __name__ == "__main__":
    main()
