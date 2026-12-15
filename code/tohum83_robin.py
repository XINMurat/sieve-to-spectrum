"""KS-83: three scales of compositeness and Robin's bound.

Protocol: audit/ks83-protocol-2026-12-15.md.
Run: python code/tohum83_robin.py   ->   audit/ks83-results/results.json
"""
import json
from math import exp, log
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks83-results"
NBIG, EULER = 10 ** 5, 0.5772156649015329


def main():
    sigma = np.zeros(NBIG + 1, np.int64)
    for d in range(1, NBIG + 1):
        sigma[d::d] += d
    g1 = all(int(sigma[n]) == sum(d for d in range(1, n + 1) if n % d == 0) for n in range(1, 2001))
    k80 = {r["c"]: r for r in json.loads((ROOT / "audit/ks80-results/results.json").read_text(encoding="utf-8"))["table"]}
    k80r = json.loads((ROOT / "audit/ks80-results/results.json").read_text(encoding="utf-8"))
    k81 = json.loads((ROOT / "audit/ks81-results/results.json").read_text(encoding="utf-8"))
    b = {int(n): v for n, v in k81["b"].items()}
    comp = sorted(n for n in b if k80[n]["robustness"] is not None)
    ab = {n: sigma[n] / n for n in comp}
    rho_r = float(spearmanr([ab[n] for n in comp], [k80[n]["robustness"] for n in comp]).correlation)
    rho_b = float(spearmanr([ab[n] for n in comp], [b[n] for n in comp]).correlation)
    top = sorted((n for n in comp if 1000 <= n <= 2000), key=lambda n: -ab[n])[:10]
    robust, lowb = set(k80r["most_robust"]), {x["n"] for x in k81["bottom10_1000_2000"]}
    n = np.arange(5041, NBIG + 1)
    R = sigma[n] / (exp(EULER) * n * np.log(np.log(n)))
    order = np.argsort(-R)[:10]
    records = [{"n": int(n[i]), "R": float(R[i]), "divisible_by_2520": bool(n[i] % 2520 == 0)} for i in order]
    gates = {"G1": bool(g1), "G2": bool(R.max() < 1)}
    preds = {"P1": bool(0.1 <= rho_r <= 0.6), "P2": bool(-0.9 <= rho_b <= -0.5), "P3": bool(len(set(top) & robust) >= 5),
             "P4": bool(len(set(top) & lowb) <= 3), "P5": bool(all(r["divisible_by_2520"] for r in records[:5]))}
    res = {"spearman_abundancy_robustness": rho_r, "spearman_abundancy_b": rho_b,
           "top10_abundant_1000_2000": [{"n": int(m), "abundancy": float(ab[m]), "in_ks80_most_robust": m in robust, "in_ks81_lowest_b": m in lowb} for m in top],
           "overlap_ks80": sorted(set(top) & robust), "overlap_ks81": sorted(set(top) & lowb),
           "robin_largest_above_5040": records, "R_5040": float(sigma[5040] / (exp(EULER) * 5040 * log(log(5040)))),
           "family_medians": {"twice a prime": float(np.median([ab[m] for m in comp if m % 2 == 0 and m // 2 in set(range(2, 1001)) - set(b)])),
                              "all composites": float(np.median(list(ab.values())))},
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
