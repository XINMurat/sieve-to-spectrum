"""KS-94: gaps of arithmetical congruence monoids; robustness inside a sequence.

Protocol: audit/ks94-protocol-2026-12-16.md. No instrument; elementary arithmetic.
Run: python code/tohum94_monoid.py   ->   audit/ks94-results/results.json
"""
import json
from math import gcd
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks94-results"
EPS, TRIALS = 0.01, 200
DELTAS = np.logspace(-6, -1, 16)
ARM_A = [(1, 2), (1, 3), (1, 4), (4, 6), (9, 12), (6, 10), (10, 15), (7, 42), (2, 2), (3, 6), (5, 20)]


def elements(a, b, N):
    e = np.arange(a, N + 1, b)
    return e[e > 1]


def table_gaps(e):
    """Exact: elements equal to no product of two elements."""
    hit = np.zeros(len(e), bool)
    top = int(e[-1])
    for m in range(len(e)):
        if int(e[m]) ** 2 > top:
            break
        P = e[m] * e[m:]
        hit |= np.isin(e, P[P <= top])
    return ~hit


def splits(e):
    """n -> list of (M, N), M <= N, both elements."""
    s = {int(n): [] for n in e}
    top = int(e[-1])
    for m in range(len(e)):
        M = int(e[m])
        if M * M > top:
            break
        for Nn in e[m:]:
            if M * int(Nn) > top:
                break
            if M * int(Nn) in s:
                s[M * int(Nn)].append((M, int(Nn)))
    return s


def irreducible_by_divisors(n, a, b):
    d = 2
    while d * d <= n:
        if n % d == 0 and d % b == a % b and (n // d) % b == a % b:
            return False
        d += 1
    return True


def covered(x):
    """With tolerance: elements within EPS of some product of two elements."""
    cov = np.zeros(len(x), bool)
    top = x[-1] + 0.5
    for m in range(len(x)):
        if x[m] * x[m] > top:
            break
        P = x[m] * x[m:]; P = P[P <= top]
        i = np.clip(np.searchsorted(x, P), 1, len(x) - 1)
        i = np.where(np.abs(P - x[i - 1]) <= np.abs(P - x[i]), i - 1, i)
        cov[i[np.abs(P - x[i]) <= EPS]] = True
    return cov


def w_of(pairs):
    return min(2 * M if M == N else N for M, N in pairs)


def w_integers(n):
    best, M = np.inf, 2
    while M * M <= n:
        if n % M == 0:
            best = min(best, 2 * M if M * M == n else n // M)
        M += 1
    return best


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def arm_a():
    rows, g1, g2, g3 = [], True, True, True
    for a, b in ARM_A:
        e = elements(a, b, 20000)
        gap = table_gaps(e)
        irr = np.array([irreducible_by_divisors(int(n), a, b) for n in e])
        same = bool((gap == irr).all()); g1 &= same
        g = gcd(a, b)
        lemma = bool(((e[~gap] - a * a) % (b * g) == 0).all()); g3 &= lemma
        thm = None
        if a > 1 and b % a == 0:
            thm = bool((~gap == ((e - a * a) % (a * b) == 0)).all()); g2 &= thm
        rows.append({"a": a, "b": b, "elements": int(len(e)), "gaps": int(gap.sum()), "gaps_equal_irreducibles": same,
                     "lemma_3_2a": lemma, "theorem_3_3": thm,
                     "gaps_that_are_composite_integers": int(sum(not is_prime(int(n)) for n in e[gap])),
                     "elements_with_two_or_more_splits": int(sum(len(v) > 1 for v in splits(e).values()))})
    e7 = elements(7, 42, 20000); e14 = elements(1, 4, 20000); s14 = splits(e14)
    four = [(31995873, 21, 1523613), (31995909, 33, 969573), (31995945, 45, 711021), (31995981, 57, 561333)]
    g4 = {"m7_42_first_five": [int(n) for n in e7[~table_gaps(e7)][:5]] == [49, 343, 637, 931, 1225],
          "m1_4_9_21_49": all(len(s14[n]) == 0 for n in (9, 21, 49)),
          "m1_4_441": s14[441] == [(9, 49), (21, 21)],
          "m9_12_four": all(u * v == n and u % 12 == 9 and v % 12 == 9 and n % 12 == 9 for n, u, v in four)}
    return rows, {"GA1": g1, "GA2": g2, "GA3": g3, "GA4": all(g4.values())}, g4


def arm_b(a, b, N):
    e = elements(a, b, N); x0 = e.astype(float); sp = splits(e)
    red = np.array([len(sp[int(n)]) > 0 for n in e])
    at_zero = bool((covered(x0) == red).all())
    U = [np.random.default_rng(s).uniform(-1, 1, len(e)) for s in range(TRIALS)]
    freq = np.zeros((len(DELTAS), len(e)))
    for j, d in enumerate(DELTAS):
        for u in U:
            freq[j] += covered(x0 + d * u)
        freq[j] /= TRIALS
        print(f"M_{a},{b}  delta {d:.2e}  reducibles covered {freq[j][red].mean():.3f}  irreducibles {freq[j][~red].mean():.3f}", flush=True)
    ld = np.log(DELTAS); rob = np.full(len(e), np.nan); state = np.array(["in"] * len(e), dtype=object)
    for i in range(len(e)):
        f = freq[:, i]
        if f[0] < 0.5:
            state[i] = "below"; continue
        j = np.flatnonzero(f < 0.5)
        if not len(j):
            state[i] = "above"; continue
        j = j[0]
        rob[i] = np.exp(ld[j - 1] + (f[j - 1] - 0.5) / (f[j - 1] - f[j]) * (ld[j] - ld[j - 1]))
    sel = red & (state == "in")
    wM = np.array([w_of(sp[int(n)]) if sp[int(n)] else np.inf for n in e])
    wZ = np.array([w_integers(int(n)) for n in e])
    nsp = np.array([len(sp[int(n)]) for n in e])
    rM, rZ = rob * wM / EPS, rob * wZ / EPS
    inr = lambda r: (r >= 1) & (r <= 4)
    diff = sel & (wM >= 1.5 * wZ)
    prime = np.array([is_prime(int(n)) for n in e])
    res = {"a": a, "b": b, "N": N, "elements": int(len(e)), "reducibles": int(red.sum()),
           "gaps_at_zero_are_irreducibles": at_zero, "all_reducibles_covered_at_smallest_delta": bool((freq[0][red] == 1).all()),
           "states": {s: int((red & (state == s)).sum()) for s in ("in", "above", "below")},
           "share_ratio_1_to_4": float(inr(rM[sel]).mean()),
           "ratio_quantiles": {q: float(np.quantile(rM[sel], float(q))) for q in ("0.05", "0.25", "0.5", "0.75", "0.95")},
           "spearman_wM": float(spearmanr(rob[sel], 1 / wM[sel]).correlation),
           "spearman_w_integers": float(spearmanr(rob[sel], 1 / wZ[sel]).correlation),
           "differing": {"count": int(diff.sum()),
                         "share_wM_in_range": float(inr(rM[diff]).mean()) if diff.any() else None,
                         "share_w_integers_in_range": float(inr(rZ[diff]).mean()) if diff.any() else None,
                         "median_ratio_wM": float(np.median(rM[diff])) if diff.any() else None,
                         "median_ratio_w_integers": float(np.median(rZ[diff])) if diff.any() else None},
           "irreducibles": {"count": int((~red).sum()), "prime": int((~red & prime).sum()), "composite_integers": int((~red & ~prime).sum()),
                            "share_always_below_0.15": float((freq[:, ~red].max(axis=0) < 0.15).mean()),
                            "mean_cover_prime": float(freq[:, ~red & prime].mean()) if (~red & prime).any() else None,
                            "mean_cover_composite": float(freq[:, ~red & ~prime].mean()) if (~red & ~prime).any() else None},
           "spearman_ratio_vs_splits": float(spearmanr(rM[sel], nsp[sel]).correlation),
           "median_ratio_by_splits": {str(k): float(np.median(rM[sel & (nsp == k)])) for k in (1, 2, 3, 4) if (sel & (nsp == k)).sum() >= 5},
           "mean_cover_reducibles": freq[:, red].mean(axis=1).tolist(), "mean_cover_irreducibles": freq[:, ~red].mean(axis=1).tolist(),
           "table": [{"n": int(n), "wM": float(wM[i]), "w": float(wZ[i]), "splits": int(nsp[i]),
                      "robustness": None if np.isnan(rob[i]) else float(rob[i]), "state": str(state[i])} for i, n in enumerate(e) if red[i]]}
    return res


def arm_c(a, b, N, etas):
    e = elements(a, b, N); sp = splits(e)
    red = np.array([len(sp[int(n)]) > 0 for n in e])
    k = (e - a) // b
    core = [np.array([(M - a) * (Nn - a) for M, Nn in sp[int(n)]], float) for n in e[red]]
    has_a = np.array([any(M == a for M, _ in sp[int(n)]) for n in e[red]])
    rows = []
    for eta in etas:
        x = a + b * (1 + eta) * k
        cov = covered(x)
        miss = np.array([np.abs(eta * ((1 + eta) * c - a * (a - 1))).min() for c in core])
        rule = miss <= EPS
        big = e[red] > 2000
        rows.append({"eta": float(eta), "reducibles_covered": float(cov[red].mean()), "irreducibles_covered": float(cov[~red].mean()),
                     "rule_right": float((rule == cov[red]).mean()),
                     "with_split_by_a_covered": float(cov[red][has_a].mean()) if has_a.any() else None,
                     "without_split_by_a_above_2000": int((~has_a & big).sum()),
                     "without_split_by_a_above_2000_covered": float(cov[red][~has_a & big].mean()) if (~has_a & big).any() else None})
    zero = bool((covered(a + b * k.astype(float)) == red).all())
    return {"a": a, "b": b, "N": N, "elements": int(len(e)), "reducibles": int(red.sum()), "gaps_at_zero_are_irreducibles": zero, "rows": rows}


def main():
    rows, gates, g4 = arm_a()
    print(json.dumps(gates), flush=True)
    B = [arm_b(1, 4, 8000), arm_b(4, 6, 12000)]
    es = EPS / 42
    mult = [0.25, 0.5, 0.8, 1.5, 3, 10]
    c7 = arm_c(7, 42, 60000, [s * m * es for m in mult for s in (1, -1)])
    c1 = arm_c(1, 4, 8000, [s * v for v in (1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3) for s in (1, -1)])
    c4 = arm_c(4, 6, 12000, [3e-4, -3e-4])
    gates["GB_arm_B"] = all(r["gaps_at_zero_are_irreducibles"] and r["all_reducibles_covered_at_smallest_delta"] for r in B)
    gates["GB_arm_C"] = all(r["gaps_at_zero_are_irreducibles"] for r in (c7, c1, c4))
    h, d, ir = B[0], B[0]["differing"], B[0]["irreducibles"]
    preds = {
        "P1": all(r["share_ratio_1_to_4"] >= 0.75 for r in B),
        "P2": all(r["spearman_wM"] >= 0.93 for r in B),
        "P3": None if d["count"] < 30 else bool(d["share_wM_in_range"] >= 0.70 and d["share_wM_in_range"] - d["share_w_integers_in_range"] >= 0.20),
        "P4": bool(ir["share_always_below_0.15"] >= 0.95 and abs(ir["mean_cover_prime"] - ir["mean_cover_composite"]) < 0.02),
        "P5": bool(h["spearman_ratio_vs_splits"] >= 0.2),
        "P6": all((r["reducibles_covered"] == 1.0) if abs(r["eta"]) < es else (r["reducibles_covered"] <= 0.15) for r in c7["rows"]),
        "P7": all(r["rule_right"] >= 0.90 for r in c1["rows"]),
        "P8": all(r["with_split_by_a_covered"] == 1.0 and (r["without_split_by_a_above_2000"] < 20 or r["without_split_by_a_above_2000_covered"] <= 0.20) for r in c4["rows"]),
    }
    res = {"eps": EPS, "trials": TRIALS, "deltas": DELTAS.tolist(), "A": rows, "A_examples": g4, "B": B,
           "C": {"M_7_42": c7, "M_1_4": c1, "M_4_6": c4}, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(r)
    for r in B:
        print({k: v for k, v in r.items() if k not in ("table", "mean_cover_reducibles", "mean_cover_irreducibles")})
    for c in (c7, c1, c4):
        print(c["a"], c["b"], c["reducibles"])
        for r in c["rows"]:
            print("  ", r)
    print(json.dumps({"gates": gates, "predictions": preds}, indent=1))


if __name__ == "__main__":
    main()
