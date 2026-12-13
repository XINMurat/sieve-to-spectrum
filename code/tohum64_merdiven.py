"""KS-64: the accuracy ladder of the minimal eigenvector at two new windows (seed G2).

Protocol: audit/ks64-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp
import numpy as np

import tohum57_minimal_ozvektor as m

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks64-results"
P30 = {2: 2, 3: 3, 4: 2, 5: 5, 7: 7, 8: 2, 9: 3, 11: 11, 13: 13, 16: 2, 17: 17, 19: 19, 23: 23, 25: 5, 27: 3, 29: 29}
CONF = {"log6": (6, {2: 2, 3: 3, 4: 2, 5: 5}, 120, 160), "log30": (30, P30, 220, 280)}
FLOOR, CEIL, NZ = -95, -2, 13


def solve(job):
    name, dps, read = job
    nmax, powers, _, _ = CONF[name]
    m.NMAX, m.POWERS = nmax, powers
    mp.mp.dps = dps
    L, K, w, P = m.parts()
    ev, a, Q, B, A = m.solve(L, K, w, P)
    out = {"name": name, "dps": dps, "dim": len(ev), "lam": [mp.nstr(x, 12) for x in ev], "lam_min": mp.nstr(ev[0], 30)}
    print(name, dps, "dim", len(ev), "lam_min", mp.nstr(ev[0], 8), flush=True)
    if read:
        mp.mp.dps = 110
        gam = [mp.zetazero(n).imag for n in range(1, NZ + 1)]
        mp.mp.dps = dps
        roots = m.zeros_of(L, w, a)
        err = [min(abs(r - g) for r in roots) if roots else mp.inf for g in gam]
        out.update({"n_roots": len(roots), "roots": [mp.nstr(r, 30) for r in roots],
                    "log10_err": [float(mp.log10(e)) if e > 0 else -999.0 for e in err]})
        print(name, "roots", len(roots), "log10 err", [round(x, 1) for x in out["log10_err"]], flush=True)
    return out


def fit(le):
    pts = [(k + 1, e) for k, e in enumerate(le) if FLOOR < e < CEIL]
    if len(pts) < 6:
        return {"n": len(pts), "slope": None, "r2": None}
    k, e = np.array(pts).T
    slope, icpt = np.polyfit(k, e, 1)
    return {"n": len(pts), "slope": float(slope), "intercept": float(icpt), "r2": float(np.corrcoef(k, e)[0, 1] ** 2)}


def main():
    jobs = [(n, CONF[n][2], True) for n in CONF] + [(n, CONF[n][3], False) for n in CONF]
    with Pool(4) as pool:
        rows = pool.map(solve, jobs, chunksize=1)
    res = {"rows": rows, "windows": {}}
    for name in CONF:
        lo = next(r for r in rows if r["name"] == name and "roots" in r)
        hi = next(r for r in rows if r["name"] == name and "roots" not in r)
        mp.mp.dps = 60
        a, b = mp.mpf(lo["lam_min"]), mp.mpf(hi["lam_min"])
        rel = abs(a - b) / abs(b)
        lam = [float(mp.mpf(x)) for x in lo["lam"]]
        le = lo["log10_err"]
        res["windows"][name] = {
            "gate": bool(a > 0 and rel < mp.mpf(10) ** -3), "gate_rel": float(rel), "dim": lo["dim"],
            "log10_lam_min": float(mp.log10(abs(a))), "n_large": sum(1 for x in lam if x > 0.5),
            "n_small": sum(1 for x in lam if x <= 0.5), "n_roots": lo["n_roots"], "log10_err": le, "fit": fit(le),
            "all_within_1e-3": bool(all(e < -3 for e in le))}
    W = res["windows"]
    ok = all(w["gate"] for w in W.values())
    res["gate"] = ok
    if ok:
        a, b = W["log6"], W["log30"]
        s = [w["fit"]["slope"] for w in (a, b)]
        res["predictions"] = {
            "P1": bool(all(13 <= w["n_large"] <= 15 for w in (a, b))),
            "P2": bool(all(w["fit"]["r2"] is not None and w["fit"]["r2"] >= 0.97 for w in (a, b))),
            "P3": bool(-22.3 <= a["log10_lam_min"] <= -13.4 and -89.3 <= b["log10_lam_min"] <= -53.6),
            "P4": bool(all(abs(w["log10_err"][0] - w["log10_lam_min"]) <= 8 for w in (a, b))),
            "P5": bool(all(w["n_roots"] == 13 and w["all_within_1e-3"] for w in (a, b))),
            "P6": bool(None not in s and abs(s[0] - s[1]) > 0.2 * max(abs(s[0]), abs(s[1])))}
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
