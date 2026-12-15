"""KS-87: primes snapped to a lattice in the logarithm, against random jitter.

Protocol: audit/ks87-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum87_kafes.py   ->   audit/ks87-results/results.json
"""
import json
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, LS, arch, atoms, freqs, lowner, pole

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks87-results"
WINDOWS = (6.0, 8.0, 10.0, 12.0, LMAX)
HS = (1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 3e-2, 1e-1)
SEEDS = (0, 1, 2)
PMAX = 1_200_000


def masses(v):
    """Positions and weights of the generalized primes with logarithms v, and their powers up to LMAX."""
    us, cs = [], []; k = 1
    while True:
        w = v[k * v <= LMAX + 1e-12]
        if not len(w):
            break
        us.append(k * w); cs.append(w * np.exp(-k * w / 2)); k += 1
    return np.concatenate(us), np.concatenate(cs)


def main():
    sv = np.ones(PMAX + 1, bool); sv[:2] = False
    for i in range(2, int(PMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    u = np.log(np.flatnonzero(sv).astype(float))
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    parts = {}
    for L in WINDOWS:
        nu, w, T = freqs(L); ip, dp = pole(w, L); ia, da = arch(w, L)
        parts[L] = (nu, w, T, L * T @ T.T, ip + ia, dp + da)

    def lam(L, v):
        nu, w, T, M, i0, d0 = parts[L]
        im, dm = atoms(w, L, *masses(v))
        return float(sl.eigh(T @ lowner(nu, w, i0 - im, d0 - dm) @ T.T, M, eigvals_only=True)[0])

    base = {L: lam(L, u) for L in WINDOWS}
    g1 = all(abs(base[L] - k55["A"]["lam_min"][LS.index(L)]) < 1e-9 for L in WINDOWS)
    rows, g2 = [], True
    for h in HS:
        s = h * np.round(u / h); g2 &= bool(np.abs(s / h - np.round(s / h)).max() < 1e-6)
        snap = lam(LMAX, s)
        jit = [lam(LMAX, u + np.random.default_rng(sd).uniform(-h / 2, h / 2, len(u))) for sd in SEEDS]
        rows.append({"h": h, "snapped": snap, "jitter": jit, "jitter_median": float(np.median(jit)),
                     "snapped_over_h": -snap / h, "ratio_snapped_to_jitter": snap / float(np.median(jit)),
                     "distinct_lattice_points": int(len(np.unique(np.round(u[u <= LMAX] / h)))), "primes_in_window": int((u <= LMAX).sum()),
                     "rms_displacement_over_h": float(np.sqrt(np.mean((s - u) ** 2)) / h)})
        print(rows[-1], flush=True)
    C = []
    for L in WINDOWS:
        v = lam(L, 1e-4 * np.round(u / 1e-4)); C.append({"L": L, "lam_min": v, "over_h": -v / 1e-4}); print(C[-1], flush=True)
    r = {x["h"]: x for x in rows}
    xs = [1e-6, 1e-5, 1e-4, 1e-3]; ys = [-r[x]["snapped"] for x in xs]
    slope = float(np.polyfit(np.log(xs), np.log(ys), 1)[0]) if min(ys) > 0 else None
    c8, cf = C[1]["lam_min"], C[-1]["lam_min"]
    gates = {"G1": bool(g1), "G2": bool(g2)}
    preds = {"P1": bool(slope is not None and 0.9 <= slope <= 1.1), "P2": bool(5 <= r[1e-5]["snapped_over_h"] <= 300),
             "P3": bool(all(r[x]["jitter_median"] < 0 and 0.5 <= r[x]["ratio_snapped_to_jitter"] <= 2 for x in (1e-5, 1e-4, 1e-3))),
             "P4": bool(c8 < 0 and cf / c8 >= 3)}
    res = {"base_lam_min": {str(L): base[L] for L in WINDOWS}, "A_B": rows, "C": C, "slope": slope, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"slope": slope, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
