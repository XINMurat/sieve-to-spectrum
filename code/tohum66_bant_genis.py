"""KS-66: KS-65 continued at L = log 14 with bands 200 and 250.

Protocol: audit/ks66-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp

from tohum65_bant import P14, solve

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks66-results"
# (name, NMAX, powers, band, digits, quadrature factor)
JOBS = [("log14", 14, P14, 250, 240, 1), ("log14", 14, P14, 250, 160, 1), ("log14", 14, P14, 200, 160, 2),
        ("log14", 14, P14, 200, 160, 1), ("log14", 14, P14, 150, 160, 1)]


def main():
    with Pool(5) as pool:
        rows = pool.map(solve, JOBS, chunksize=1)
    mp.mp.dps = 60
    get = lambda om, dps=160, qf=1: next(r for r in rows if (r["omega"], r["dps"], r["qf"]) == (om, dps, qf))
    lam = lambda *a: mp.mpf(get(*a)["lam_min"])
    rel = lambda a, b: abs(a - b) / abs(b)
    g2a, g2b = rel(lam(250), lam(250, 240)), rel(lam(200), lam(200, 160, 2))
    gates = {"G1": bool(rel(lam(150), mp.mpf("4.54131963e-64")) < mp.mpf(10) ** -6),
             "G2": bool(g2a < mp.mpf(10) ** -3 and g2b < mp.mpf(10) ** -6),
             "G2_precision_rel": float(g2a), "G2_quadrature_rel": float(g2b),
             "G3": bool(all(r["positive"] for r in rows) and lam(150) >= lam(200) >= lam(250))}
    l = {om: float(mp.log10(lam(om))) for om in (150, 200, 250)}
    small = {om: get(om)["dim"] - get(om)["n_large"] for om in (150, 200, 250)}
    res = {"rows": rows, "gates": gates, "log10_lam_min": l, "n_not_large": small}
    if gates["G1"] and gates["G2"] and gates["G3"]:
        res["predictions"] = {"P1": bool(-67.0 <= l[250] <= -64.5), "P2": bool(abs(l[250] - l[200]) < 1),
                              "P3": bool(small[200] in (14, 15) and small[250] in (14, 15)), "P4": bool(l[250] < -64.5)}
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
