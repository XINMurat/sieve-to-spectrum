"""KS-77: how much of the prime side pins one prime.

Protocol: audit/ks77-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum77_fiyat.py   ->   audit/ks77-results/results.json
"""
import json
from math import exp, log
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, XMAX, arch, atoms, freqs, lowner, pole, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks77-results"
L = LMAX
TARGETS = (10007, 1009)
DELTAS = (-0.03, -0.01, -0.003, 0.003, 0.01, 0.03)


def dens(w, a, b):
    """The measure e^{u/2} du on [a, b], in the form atoms() returns."""
    al = 0.5 + 1j * w
    F = lambda u: np.exp(al * u) / al
    F1 = lambda u: np.exp(al * u) * (al * u - 1) / al ** 2
    s, s1 = F(b) - F(a), F1(b) - F1(a)
    return s.imag, 2 * (L * s - s1).real


def complement(R):
    out, x = [], 0.0
    for a, b in sorted(R):
        if a > x:
            out.append((x, a))
        x = max(x, b)
    if x < L:
        out.append((x, L))
    return out


def configs(p):
    u = log(p)
    clip = lambda a, b: (max(a, 0.0), min(b, L))
    small = (0.0, log(round(p ** 0.5)))
    c = [("F", "full", [(0.0, L)])]
    c += [("S", f"Y={Y}", [(0.0, log(Y))]) for Y in (round(p ** 0.5), round(p ** 0.75), p // 2)]
    c += [("N", f"r={r}", [clip(u - r, u + r)]) for r in (0.2, 1.0, 2.0)]
    c += [("SN", f"r={r}", [small, clip(u - r, u + r)]) for r in (0.2, 1.0, 2.0)]
    c += [("C", f"r={r}", [(0.0, u - r), clip(u + r, L)]) for r in (0.05, 0.2, 1.0)]
    c += [("T", f"Z={k}p", [(0.0, log(k * p))]) for k in (2, 10)]
    c += [("T", f"l={e}", [(0.0, L - e)]) for e in (0.7, 0.2, 0.05)]
    return c


def main():
    nu, w, T = freqs(L)
    M = L * T @ T.T
    low = lambda im, dg: float(sl.eigh(T @ lowner(nu, w, im, dg) @ T.T, M, eigvals_only=True)[0])
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    us, cs = weights(np.flatnonzero(sv))
    ip, dp = pole(w, L); ia, da = arch(w, L)
    al = -0.5 + 1j * w
    sm = (np.exp(al * L) - 1) / al; sm1 = (np.exp(al * L) * (al * L - 1) + 1) / al ** 2
    iw, dw = dens(w, 0.0, L)
    g3 = float(max(np.abs(ip - iw - sm.imag).max(), np.abs(dp - dw - 2 * (L * sm - sm1).real).max()))
    rows = []
    for p in TARGETS:
        u, c = log(p), log(p) / p ** 0.5
        rest = np.abs(us - u) > 1e-12
        ur, cr = us[rest], cs[rest]
        for arm, label, R in configs(p):
            inside = np.zeros(len(ur), bool)
            for a, b in R:
                inside |= (ur > a - 1e-12) & (ur <= b + 1e-12)
            im, dm = atoms(w, L, ur[inside], cr[inside])
            for a, b in complement(R):
                i2, d2 = dens(w, a, b); im = im + i2; dm = dm + d2
            lam = {}
            for d in (0.0,) + DELTAS:
                it, dt = atoms(w, L, np.array([u + d]), np.array([c]))
                lam[d] = low(ip - im - it + ia, dp - dm - dt + da)
            l0 = lam[0.0]
            rows.append({"p": p, "arm": arm, "case": label, "n_known": int(inside.sum()), "lam0": l0,
                         "lam_moved": {str(d): lam[d] for d in DELTAS},
                         "positive": bool(l0 >= -1e-6), "located": bool(all(lam[d] < l0 - 1e-9 for d in DELTAS)),
                         "drop_plus_0.01": l0 - lam[0.01]})
            print(f"p={p:<6} {arm:<2} {label:<8} known {inside.sum():>6}  lam0 {l0:+.4e}  "
                  + "  ".join(f"{l0 - lam[d]:+.2e}" for d in DELTAS)
                  + f"  pos {rows[-1]['positive']}  loc {rows[-1]['located']}", flush=True)
        full = next(r for r in rows if r["p"] == p and r["arm"] == "F")["drop_plus_0.01"]
        for r in rows:
            if r["p"] == p:
                r["pinning_share"] = r["drop_plus_0.01"] / full
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k73 = json.loads((ROOT / "audit/ks73-results/results.json").read_text(encoding="utf-8"))
    ref = next(r for r in k73["rows"] if r["p"] == 10007 and r["move"] == "0.01")["lam_min"]
    get = lambda p, arm, case=None: [r for r in rows if r["p"] == p and r["arm"] == arm and case in (None, r["case"])]
    f = get(10007, "F")[0]
    gates = {"G1": bool(abs(f["lam_moved"]["0.01"] - ref) < 1e-9), "G2": bool(abs(f["lam0"] - k55["A"]["lam_min"][-1]) < 1e-9),
             "G3": bool(g3 < 1e-9)}
    arm = lambda *a: [r for r in rows if r["arm"] in a]
    edge = [r for r in rows if r["arm"] == "T" and r["case"] == "l=0.05"]
    preds = {"P1": bool(all(not r["positive"] and not r["located"] for r in arm("S"))),
             "P2": bool(all(not r["positive"] for r in arm("N", "SN"))),
             "P3": bool(all(not r["positive"] for r in arm("C"))),
             "P4": bool(all(r["lam0"] > -1e-4 and r["located"] for r in edge)),
             "P5": bool(all(r["lam0"] < -1e-3 for r in arm("T") if r["case"] != "l=0.05")),
             "P6": bool(all(r["positive"] == r["located"] for r in rows)),
             "P7": bool(all(0.9 <= r["pinning_share"] <= 1.1 for r in edge))}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps({"L": L, "deltas": DELTAS, "g3_max_diff": g3, "rows": rows, "gates": gates,
                                                  "predictions": preds}, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
