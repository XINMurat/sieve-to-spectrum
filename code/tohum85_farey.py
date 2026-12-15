"""KS-85: Farey fractions and Redheffer's matrix.

Protocol: audit/ks85-protocol-2026-12-15.md.
Run: python code/tohum85_farey.py   ->   audit/ks85-results/results.json
"""
import json
from math import floor, log2
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks85-results"
ORDERS = (50, 100, 200, 500, 1000, 2000)
NMAX = 2000


def main():
    mu = np.ones(NMAX + 1, int); isp = np.ones(NMAX + 1, bool); isp[:2] = False; phi = np.arange(NMAX + 1)
    for p in range(2, NMAX + 1):
        if isp[p]:
            isp[2 * p::p] = False; mu[p::p] *= -1; mu[p * p::p * p] = 0; phi[p::p] -= phi[p::p] // p
    M = np.cumsum(mu[1:]); M = np.concatenate([[0], M])
    rows, g1, g2 = [], True, True
    for N in ORDERS:
        qs, vals = [], []
        for q in range(1, N + 1):
            a = np.arange(1, q + 1); a = a[np.gcd(a, q) == 1]
            qs.append(np.full(len(a), q)); vals.append(a / q)
        r = np.concatenate(vals); q = np.concatenate(qs); o = np.argsort(r, kind="stable"); r, q = r[o], q[o]
        A = len(r); d = r - np.arange(1, A + 1) / A
        g1 &= A == int(phi[1:N + 1].sum()); cosum = float(np.cos(2 * np.pi * r).sum()); g2 &= abs(cosum - M[N]) < 1e-6
        row = {"N": N, "count": A, "D1": float(np.abs(d).sum()), "D2": float((d * d).sum()), "D1_over_sqrtN": float(np.abs(d).sum() / N ** 0.5),
               "mertens": int(M[N]), "cos_sum": cosum}
        if N == 2000:
            big = q > 1000; pq = big & isp[q]; cq = big & ~isp[q]
            row.update({"mean_abs_delta_prime_q": float(np.abs(d[pq]).mean()), "mean_abs_delta_composite_q": float(np.abs(d[cq]).mean()),
                        "n_prime_q": int(pq.sum()), "n_composite_q": int(cq.sum())})
        rows.append(row); print(row, flush=True)
    slope = float(np.polyfit(np.log(ORDERS), np.log([x["D1"] for x in rows]), 1)[0])
    ratios = [x["D1_over_sqrtN"] for x in rows]
    g3, ones = True, {}
    for n in range(1, 201):
        i = np.arange(1, n + 1)
        R = ((i[None, :] % i[:, None] == 0) | (i[None, :] == 1)).astype(float)
        g3 &= round(float(np.linalg.det(R))) == int(M[n])
        if n in (100, 200):
            ev = np.linalg.eigvals(R); ones[n] = int((np.abs(ev - 1) < 1e-6).sum())
            big = sorted(ev[np.abs(ev - 1) >= 1e-6], key=lambda v: -abs(v))
            ones[f"others_{n}"] = [[float(v.real), float(v.imag)] for v in big]
    last = rows[-1]; pr = last["mean_abs_delta_prime_q"] / last["mean_abs_delta_composite_q"]
    gates = {"G1": bool(g1), "G2": bool(g2), "G3": bool(g3)}
    preds = {"P1": bool(0.3 <= slope <= 0.7), "P2": bool(max(ratios) / min(ratios) < 3), "P3": bool(0.8 <= pr <= 1.2),
             "P4": bool(all(ones[n] == n - floor(log2(n)) - 1 for n in (100, 200)))}
    res = {"farey": rows, "slope_logD1_logN": slope, "prime_over_composite_denominator": pr, "redheffer_eigenvalues_equal_1": {str(k): v for k, v in ones.items()},
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"slope": slope, "prime/composite": pr, "ones": {k: v for k, v in ones.items() if isinstance(k, int)},
                      "others_100": ones["others_100"], "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
