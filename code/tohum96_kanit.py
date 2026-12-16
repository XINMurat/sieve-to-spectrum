"""KS-96: numerical checks of the statements in paper/en/gap-definition-proofs.md.

Protocol: audit/ks96-protocol-2026-12-16.md.
Run: python code/tohum96_kanit.py   ->   audit/ks96-results/results.json
"""
import json
import random
import sys
from fractions import Fraction
from math import log, sqrt
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tohum94_monoid as t94
import tohum95_beurling as t95

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks96-results"
EPS = 0.01


def mu(M, N, a, eta):
    return eta * ((1 + eta) * (M - a) * (N - a) - a * (a - 1))


def stretched(a, b, top, eta):
    e = t94.elements(a, b, top)
    return e, a + b * (1 + eta) * ((e - a) // b), t94.splits(e)


def c1():
    rnd = random.Random(0); bad = 0
    for _ in range(10000):
        a, b = rnd.choice(t94.ARM_A)
        m, n = rnd.randint(0, 500), rnd.randint(0, 500)
        eta = Fraction(rnd.randint(-999, 999), 1000)
        d = b * (1 + eta); M, N = a + b * m, a + b * n
        x = lambda v: a + d * Fraction(v - a, b)
        bad += x(M) * x(N) - x(M * N) != mu(M, N, a, eta)
    return {"cases": 10000, "violations": bad, "pass": bad == 0}


def rule_vs_table(a, b, top, eta):
    e, x, sp = stretched(a, b, top, eta)
    cov = t94.covered(x)
    best = np.array([min((abs(mu(M, N, a, eta)) for M, N in sp[int(n)]), default=np.inf) for n in e])
    rule = best <= EPS
    diff = rule != cov
    ties = int((diff & (np.abs(best - EPS) < 1e-9)).sum())
    return e, cov, rule, int(diff.sum()), ties, sp


def c2():
    rows = []
    for a, b, top in ((1, 4, 8000), (4, 6, 12000), (7, 42, 20000), (2, 2, 4000), (3, 3, 240)):
        X = int(t94.elements(a, b, top)[-1]); etaH = (b - 2 * EPS) / (3 * (X + b))
        for s in (0.1, 0.3, 0.6, 1.0):
            for sg in (1, -1):
                e, cov, rule, nd, ties, _ = rule_vs_table(a, b, top, sg * s * etaH)
                rows.append({"a": a, "b": b, "X": X, "eta": sg * s * etaH, "elements": int(len(e)), "covered": int(cov.sum()),
                             "disagreements": nd, "ties": ties})
    return {"rows": rows, "pass": all(r["disagreements"] == r["ties"] for r in rows)}


def c3():
    out = {}
    for f in (0.9, 1.1):
        e, cov, rule, nd, ties, sp = rule_vs_table(7, 42, 20000, f * EPS / 42)
        red = np.array([len(sp[int(n)]) > 0 for n in e])
        out[f"m7_42_at_{f}"] = {"reducibles": int(red.sum()), "covered": int(cov[red].sum())}
    e, cov, rule, nd, ties, sp = rule_vs_table(3, 3, 240, 2.5e-3)
    red = np.array([len(sp[int(n)]) > 0 for n in e])
    out["m3_3"] = {"reducibles": int(red.sum()), "covered_reducibles": [int(n) for n in e[red & cov]], "rule_says": [int(n) for n in e[red & rule]]}
    ok = (out["m7_42_at_0.9"]["covered"] == out["m7_42_at_0.9"]["reducibles"] and out["m7_42_at_1.1"]["covered"] == 0
          and out["m3_3"]["covered_reducibles"] == out["m3_3"]["rule_says"] and 36 in out["m3_3"]["covered_reducibles"])
    out["pass"] = bool(ok)
    return out


def mc_split(M, N, d, trials, rng):
    eM, eN, en = (rng.uniform(-d, d, trials) for _ in range(3))
    return float((np.abs((M + eM) * (N + eN) - (M * N + en)) <= EPS).mean())


def c4(rng):
    rows = []; T = 2_000_000
    for M, N, d in ((5, 33, 6e-4), (5, 33, 5e-3), (9, 49, 4e-4), (3, 1001, 2e-5), (21, 45, 2e-3), (2, 7, 0.02)):
        hyp = (M + 1) * d + EPS <= d * (N - d)
        f = mc_split(M, N, d, T, rng); p = EPS / (2 * d * d) * log((N + d) / (N - d))
        se = sqrt(p * (1 - p) / T)
        rows.append({"M": M, "N": N, "delta": d, "hypothesis": bool(hyp), "observed": f, "formula": p, "first_order": EPS / (N * d),
                     "deviation_in_se": (f - p) / se})
    return {"rows": rows, "pass": all(r["hypothesis"] and abs(r["deviation_in_se"]) <= 4 for r in rows)}


def c5(rng):
    rows = []; T = 2_000_000
    for M, d in ((21, 4e-4), (7, 2e-3), (3, 0.01)):
        hyp = d + EPS <= 2 * M * d - d * d
        e, en = rng.uniform(-d, d, T), rng.uniform(-d, d, T)
        f = float((np.abs((M + e) ** 2 - (M * M + en)) <= EPS).mean())
        lo, hi = EPS / (2 * d * sqrt(M * M + d + EPS)), EPS / (2 * d * sqrt(M * M - d - EPS))
        se = sqrt(f * (1 - f) / T)
        rows.append({"M": M, "delta": d, "hypothesis": bool(hyp), "observed": f, "lower": lo, "upper": hi,
                     "inside_within_4se": bool(lo - 4 * se <= f <= hi + 4 * se)})
    return {"rows": rows, "pass": all(r["hypothesis"] and r["inside_within_4se"] for r in rows)}


def c6(rng):
    rows = []
    for M, N in ((33, 37), (45, 57), (49, 77), (61, 65)):
        d = EPS / (N + M - sqrt(2 * M * N))
        rows.append({"M": M, "N": N, "delta": d, "observed": mc_split(M, N, d, 2_000_000, rng), "delta_N_over_eps": d * N / EPS})
    return {"rows": rows, "pass": all(0.47 <= r["observed"] <= 0.53 for r in rows)}


def c7():
    tab = json.loads((ROOT / "audit" / "ks94-results" / "results.json").read_text(encoding="utf-8"))["B"][0]
    assert (tab["a"], tab["b"]) == (1, 4)
    sp = t94.splits(t94.elements(1, 4, 8000))
    r = []
    for row in tab["table"]:
        s = sp[row["n"]]
        if len(s) == 1 and s[0][1] >= 2 * s[0][0] + 2 and row["robustness"] is not None:
            r.append(row["robustness"] / (2 * EPS / s[0][1]))
    r = np.array(r)
    return {"elements": int(len(r)), "median": float(np.median(r)), "quantiles_5_95": [float(np.quantile(r, 0.05)), float(np.quantile(r, 0.95))],
            "pass": bool(0.95 <= np.median(r) <= 1.15)}


def c8():
    rows = []
    for j in range(2, 7):
        h = np.pi / 3 * 10.0 ** (-j); al = 2 + h
        g, c, _ = t95.system_one_replaced(al, t95.XR)
        mis = g[t95.nearest(c, g) <= EPS]; mis = mis[mis != al]
        lhs = (h / al) * (mis + EPS) * np.log(mis + EPS) / np.log(al)
        rows.append({"j": j, "h": float(h), "misread": int(len(mis)), "smallest_misread": float(mis.min()), "violations": int((lhs < 1 - EPS).sum()),
                     "smallest_value_of_left_side": float(lhs.min())})
    return {"rows": rows, "pass": all(r["violations"] == 0 for r in rows)}


def near_power(g, al, k, eps):
    t = g / al ** k
    m = 2 * np.rint((t - 1) / 2) + 1
    return (m >= 1) & (np.abs(al ** k * m - g) <= eps)


def c9():
    g = t95.primes_to(t95.XR)[1:].astype(float); al = np.e - 0.6; rows = []
    for k in (1, 2, 3, 4):
        f = float(near_power(g, al, k, EPS).mean()); p = EPS / al ** k; se = sqrt(p * (1 - p) / len(g))
        rows.append({"k": k, "observed": f, "formula": p, "deviation_in_se": (f - p) / se})
    return {"primes": int(len(g)), "rows": rows, "pass": all(abs(r["deviation_in_se"]) <= 4 for r in rows)}


def c10():
    al = 5 ** 0.5
    gens, comps, _ = t95.system_one_replaced(al, t95.XR)
    g = gens[gens != al]; rows = []
    even = np.zeros(len(g), bool); k = 2
    while al ** k <= t95.XR:
        even |= near_power(g, al, k, 0.03); k += 2
    for eps in (0.003, 0.01, 0.03):
        f = float((t95.nearest(comps, g) <= eps).mean()); p = eps / al; se = sqrt(p * (1 - p) / len(g))
        rows.append({"eps": eps, "observed": f, "formula": p, "deviation_in_se": (f - p) / se})
    ev = [float(v) for v in g[even]]
    return {"primes": int(len(g)), "rows": rows, "misread_through_even_power": ev,
            "pass": bool(all(abs(r["deviation_in_se"]) <= 4 for r in rows) and ev == [5.0])}


def main():
    rng = np.random.default_rng(0)
    res = {}
    for name, fn in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", lambda: c4(rng)), ("C5", lambda: c5(rng)), ("C6", lambda: c6(rng)),
                     ("C7", c7), ("C8", c8), ("C9", c9), ("C10", c10)):
        res[name] = fn()
        short = {k: v for k, v in res[name].items() if k != "rows"} if name == "C2" else res[name]
        print(name, json.dumps(short)[:1500], flush=True)
    res["checks"] = {k: v["pass"] for k, v in res.items()}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res["checks"]))


if __name__ == "__main__":
    main()
