"""KS-91: the archimedean term alone, the limit q -> 1 of the line, and primes switched on from below.

Protocol: audit/ks91-protocol-2026-12-16.md. Instrument: tohum55_weil_formu; only its band constant is set.
Run: python code/tohum91_duz.py   ->   audit/ks91-results/results.json
"""
import json
from math import log
from pathlib import Path

import numpy as np
import scipy.linalg as sl

import tohum55_weil_formu as t55
from tohum89_tarak import piece

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks91-results"
L = t55.LMAX
BANDS = (10.0, 20.0, 40.0, 80.0, 160.0)
YS = (1, 10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6)


def summary(ev):
    return {"lam_min": float(ev[0]), "lam_max": float(ev[-1]), "below_-1e-6": int((ev < -1e-6).sum()), "above_1e-6": int((ev > 1e-6).sum()),
            "sum": float(ev.sum()), "dimension": int(len(ev))}


def prime_powers(Y):
    """Atoms of every prime power n <= Y: position log n, weight log p / sqrt(n)."""
    sv = np.ones(Y + 1, bool); sv[:2] = False
    for i in range(2, int(Y ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    us, cs = [], []
    for p in np.flatnonzero(sv):
        n = int(p)
        while n <= Y:
            us.append(log(n)); cs.append(log(p) / n ** 0.5); n *= int(p)
    return np.array(us), np.array(cs)


def main():
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    res = {"A": [], "B": [], "C": []}
    for band in BANDS:
        t55.OMEGA = band
        nu, w, T = t55.freqs(L); ip, dp = t55.pole(w, L); ia, da = t55.arch(w, L); M = L * T @ T.T

        def eig(im, dm):
            return sl.eigh(T @ t55.lowner(nu, w, ip + ia - im, dp + da - dm) @ T.T, M, eigvals_only=True)

        ev = eig(*piece(w, L, 0.5)); row = {"band": band, **summary(ev)}
        if band == 40.0:
            row["eigenvalues"] = ev.tolist()
        res["A"].append(row); print("A", {k: v for k, v in row.items() if k != "eigenvalues"}, flush=True)
        if band != 40.0:
            continue
        for h in (0.2, 0.1, 0.05, 0.02, 0.01):
            x = h * np.arange(1, int(L / h + 1e-9) + 1)
            res["B"].append({"h": h, **summary(eig(*t55.atoms(w, L, x, h * np.exp(x / 2))))}); print("B", res["B"][-1], flush=True)
        for Y in YS:
            i0, d0 = piece(w, L, 0.5)
            if Y > 1:
                i1, d1 = piece(w, log(Y), 0.5); ia_, da_ = t55.atoms(w, L, *prime_powers(Y))
                i0, d0 = i0 - i1 + ia_, d0 - d1 + da_
            ev = eig(i0, d0); res["C"].append({"Y": Y, **summary(ev)})
            if Y == 10 ** 6:
                res["C"][-1]["eigenvalues"] = ev.tolist()
            print("C", {k: v for k, v in res["C"][-1].items() if k != "eigenvalues"}, flush=True)
    A = {x["band"]: x for x in res["A"]}; C = res["C"]
    bs = (20.0, 40.0, 80.0, 160.0)
    slope = float(np.polyfit(np.log(bs), [A[b]["lam_max"] for b in bs], 1)[0])
    gates = {"G1": bool(abs(C[-1]["lam_min"] - k55["A"]["lam_min"][-1]) < 1e-9),
             "G2": bool(abs(C[0]["lam_min"] - A[40.0]["lam_min"]) < 1e-9 and abs(C[0]["lam_max"] - A[40.0]["lam_max"]) < 1e-9)}
    preds = {"P1": bool(all(-3 <= A[b]["lam_min"] <= -0.5 for b in bs)), "P2": bool(0.7 <= slope <= 1.3),
             "P3": bool(all(15 <= A[b]["below_-1e-6"] <= 45 for b in bs)),
             "P4": bool(all(abs(x["lam_min"] - A[40.0]["lam_min"]) < 0.05 and abs(x["lam_max"] - A[40.0]["lam_max"]) < 0.05 for x in res["B"] if x["h"] <= 0.05)),
             "P5": bool(all(b["lam_min"] >= a["lam_min"] - 1e-9 for a, b in zip(C[:-1], C[1:])))}
    res.update({"slope_lam_max_vs_log_band": slope, "gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"slope": slope, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
