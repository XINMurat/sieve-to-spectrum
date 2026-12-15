"""KS-81: the binomial scale of composites.

Protocol: audit/ks81-protocol-2026-12-15.md. No instrument; elementary arithmetic.
Run: python code/tohum81_binom.py   ->   audit/ks81-results/results.json
"""
import json
from fractions import Fraction
from math import comb
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks81-results"
N = 2000


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def digit_sum(x, p):
    s = np.zeros_like(x)
    while x.any():
        s += x % p; x = x // p
    return s


def divisible(n, f):
    k = np.arange(1, n)
    ok = np.ones(n - 1, bool)
    for p, a in f.items():
        carries = (digit_sum(k.copy(), p) + digit_sum(n - k, p) - int(digit_sum(np.array([n]), p)[0])) // (p - 1)
        ok &= carries >= a
    return ok


def main():
    F = {n: factor(n) for n in range(2, N + 1)}
    g1 = all(bool((divisible(n, F[n]) == np.array([comb(n, k) % n == 0 for k in range(1, n)])).all()) for n in range(2, 301))
    good = {n: int(divisible(n, F[n]).sum()) for n in F}
    b = {n: good[n] / (n - 1) for n in F}
    prime = {n: len(F[n]) == 1 and list(F[n].values())[0] == 1 for n in F}
    comp = [n for n in F if not prime[n]]
    g2 = all(good[n] == n - 1 for n in F if prime[n]) and all(good[n] < n - 1 for n in comp)
    g3 = all(Fraction(good[n], n - 1) == Fraction(n - n // p, n - 1) for n in F if len(F[n]) == 1 for p in F[n])
    sqfree = [n for n in comp if max(F[n].values()) == 1]
    mult4 = [n for n in comp if n % 4 == 0]
    k80 = {r["c"]: r for r in json.loads((ROOT / "audit/ks80-results/results.json").read_text(encoding="utf-8"))["table"]}
    both = [n for n in comp if k80[n]["robustness"] is not None]
    rho = float(spearmanr([b[n] for n in both], [k80[n]["robustness"] for n in both]).correlation)
    rho_w = float(spearmanr([b[n] for n in both], [1 / k80[n]["w"] for n in both]).correlation)
    big = sorted((n for n in comp if 1000 <= n <= 2000), key=lambda n: -b[n])
    top, bottom = big[:10], big[-10:][::-1]
    k80_least = json.loads((ROOT / "audit/ks80-results/results.json").read_text(encoding="utf-8"))["least_robust"]
    nfac = lambda n: sum(F[n].values())
    med = lambda L: float(np.median([b[n] for n in L]))
    groups = {"squarefree, 2 primes": [n for n in sqfree if len(F[n]) == 2], "squarefree, 3 or more primes": [n for n in sqfree if len(F[n]) >= 3],
              "p^2 exactly divides for some p (no cube)": [n for n in comp if max(F[n].values()) == 2],
              "a cube or higher divides": [n for n in comp if max(F[n].values()) >= 3], "multiples of 4": mult4,
              "odd multiples of 9": [n for n in comp if n % 9 == 0 and n % 2 == 1], "twice a prime": [n for n in comp if n % 2 == 0 and prime.get(n // 2, False) and n > 4]}
    gates = {"G1": bool(g1), "G2": bool(g2), "G3": bool(g3)}
    preds = {"P1": bool(med(sqfree) >= 0.9), "P2": bool(med(sqfree) - med(mult4) >= 0.1), "P3": bool(-0.5 < rho < 0),
             "P4": bool(all(nfac(n) == 2 for n in top)), "P5": bool(len(set(top) & set(k80_least)) <= 2)}
    res = {"N": N, "median_squarefree": med(sqfree), "median_mult4": med(mult4), "spearman_b_robustness": rho, "spearman_b_inverse_w": rho_w,
           "groups": {g: {"count": len(L), "median": med(L), "min": min(b[n] for n in L), "max": max(b[n] for n in L)} for g, L in groups.items()},
           "top10_1000_2000": [{"n": n, "b": b[n], "factors": {str(p): a for p, a in F[n].items()}} for n in top],
           "bottom10_1000_2000": [{"n": n, "b": b[n], "factors": {str(p): a for p, a in F[n].items()}} for n in bottom],
           "overlap_with_ks80_least_robust": sorted(set(top) & set(k80_least)),
           "b": {str(n): b[n] for n in comp}, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in res.items() if k != "b"}, indent=1))


if __name__ == "__main__":
    main()
