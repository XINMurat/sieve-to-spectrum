"""KS-78: a Beurling system with the same form.

Protocol: audit/ks78-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum78_beurling.py   ->   audit/ks78-results/results.json

Second version (after the first run, see the results page): the least-squares cut-off is 1e-11 instead of 1e-13
and the iteration returns its best iterate instead of its last. The first run is kept as results-run1.json.
"""
import json
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, XMAX, arch, atoms, freqs, lowner, pole, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks78-results"
L = LMAX
DS = (0.001, 0.01, 0.03, 0.1)
XB = 10 ** 5
RCOND = 1e-11
nu, w, T = freqs(L)
M = L * T @ T.T


def reading(v, kmax, jac=False):
    """(im, dg) of the Beurling primes e^v with their powers; optionally the Jacobian in v."""
    s = np.zeros(len(w), complex); s1 = np.zeros(len(w), complex)
    J = np.zeros((2 * len(w), len(v))) if jac else None
    for k in range(1, int(kmax.max()) + 1):
        idx = np.flatnonzero((kmax >= k) & (k * v <= L + 1e-12))
        if not len(idx):
            continue
        x = v[idx]; al = k * (-0.5 + 1j * w[:, None]); e = np.exp(al * x[None, :])
        s += (e * x).sum(1); s1 += (e * k * x * x).sum(1)
        if jac:
            ds = e * (1 + al * x); ds1 = k * e * (2 * x + al * x * x)
            J[:len(w), idx] += ds.imag; J[len(w):, idx] += 2 * (L * ds - ds1).real
    r = np.concatenate([s.imag, 2 * (L * s - s1).real])
    return (r, J) if jac else r


def beurling_irregularity(g):
    g = np.sort(g); out = []; stack = [(1.0, 0)]
    while stack:
        val, i = stack.pop()
        for j in range(i, len(g)):
            nv = val * g[j]
            if nv > XB:
                break
            out.append(nv); stack.append((nv, j))
    a = np.sort(np.array(out)); i = np.arange(1, len(a) + 1)
    return len(a), float(max(np.abs(i + 1 - a).max(), np.abs(i - a).max(), abs(len(a) + 1 - XB)))


def main():
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    primes = np.flatnonzero(sv)
    ip, dp = pole(w, L); ia, da = arch(w, L)
    n = len(w)
    it, dt = atoms(w, L, *weights(primes))
    low = lambda im, dg: float(sl.eigh(T @ lowner(nu, w, ip - im + ia, dp - dg + da) @ T.T, M, eigvals_only=True)[0])
    mdiff = lambda dr: float(np.abs(T @ lowner(nu, w, dr[:n], dr[n:]) @ T.T).max())
    lam_true = low(it, dt)
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    kall = np.floor(L / np.log(primes) + 1e-9)
    r_all = reading(np.log(primes), kall)
    g2 = float(np.abs(r_all - np.concatenate([it, dt])).max())

    def setup(S):
        v0 = np.log(S.astype(float)); km = np.floor(L / v0 + 1e-9)
        r0, J0 = reading(v0, km, jac=True)
        lam = lambda v: low(it + (reading(v, km) - r0)[:n], dt + (reading(v, km) - r0)[n:])
        return v0, km, r0, J0, lam

    def newton(v, v0, km, r0):
        best = (np.inf, v, 0)
        for step in range(51):
            r, J = reading(v, km, jac=True)
            md = mdiff(r - r0)
            if np.isfinite(md) and md < best[0]:
                best = (md, v, step)
            if md < 1e-10:
                return v, True, step, md
            if step == 50 or not np.isfinite(md) or np.abs(v - v0).max() > 1.0:
                break
            v = v - np.linalg.lstsq(J, r - r0, rcond=RCOND)[0]
        return best[1], False, best[2], best[0]

    def describe(v, v0, S):
        d = v - v0
        return {"max_abs_delta": float(np.abs(d).max()), "median_abs_delta": float(np.median(np.abs(d))),
                "max_in_mean_gaps": float((np.abs(d) * S / np.log(S)).max())}

    res = {"L": L, "lam_true": lam_true}
    # arm K and R
    S = primes[(primes > 10 ** 3) & (primes <= 10 ** 4)]
    v0, km, r0, J0, lam = setup(S)
    sing = np.linalg.svd(J0, compute_uv=False)
    res["K_jacobian"] = {"n_primes": int(len(S)), "n_numbers": int(2 * n), "rank_1e-10": int((sing > 1e-10 * sing[0]).sum()),
                         "rank_1e-6": int((sing > 1e-6 * sing[0]).sum())}
    print(res["K_jacobian"], flush=True)
    z = np.random.default_rng(0).standard_normal(len(S))
    z = z - np.linalg.lstsq(J0, J0 @ z, rcond=RCOND)[0]
    perm = np.random.default_rng(1).permutation(len(S))
    K, R, best = [], [], None
    for d in DS:
        v, ok, steps, md = newton(v0 + z * d / np.abs(z).max(), v0, km, r0)
        row = {"d": d, "converged": bool(ok), "steps": steps, "matrix_diff": md, "lam_min": lam(v), **describe(v, v0, S)}
        K.append(row); print("K", row, flush=True)
        vr = v0 + (v - v0)[perm]
        rr = {"d": d, "lam_min": lam(vr), "matrix_diff": mdiff(reading(vr, km) - r0), **describe(vr, v0, S)}
        R.append(rr); print("R", rr, flush=True)
        if ok:
            best = (d, v, vr)
    res["K"], res["R"] = K, R
    # arm L
    SL = primes[primes <= 100]
    v0L, kmL, r0L, J0L, lamL = setup(SL)
    U, sg, Vt = np.linalg.svd(J0L, full_matrices=False)
    start = v0L + Vt[-1] * 1e-3 / np.abs(Vt[-1]).max()
    vL, okL, stepsL, mdL = newton(start, v0L, kmL, r0L)
    res["L_arm"] = {"n_primes": int(len(SL)), "sing_ratio_min": float(sg[-1] / sg[0]), "lam_min_start": lamL(start),
                    "converged": bool(okL), "steps": stepsL, "matrix_diff": mdL, "final": describe(vL, v0L, SL)}
    print("L", res["L_arm"], flush=True)
    # integers
    small = primes[primes <= XB].astype(float)
    cnt, irr = beurling_irregularity(small)
    ints = {"true": {"count": cnt, "max_dev": irr}}
    if best:
        d, v, vr = best
        for name, vv in (("K", v), ("R", vr)):
            g = small.copy(); g[np.isin(small, S)] = S * np.exp(vv - v0)
            c, i = beurling_irregularity(g); ints[name] = {"d": d, "count": c, "max_dev": i}
    res["integers"] = ints; print(ints, flush=True)
    gates = {"G1": bool(abs(lam_true - k55["A"]["lam_min"][-1]) < 1e-9), "G2": bool(g2 < 1e-9),
             "G3": bool(cnt == XB - 1 and irr <= 1 + 1e-9)}
    kd = {r["d"]: r for r in K}; rd = {r["d"]: r for r in R}; la = res["L_arm"]
    preds = {"P1": bool(kd[0.01]["converged"] and kd[0.01]["max_abs_delta"] >= 0.005 and kd[0.01]["lam_min"] >= -1e-6),
             "P2": bool(kd[0.1]["converged"] and kd[0.1]["max_abs_delta"] >= 0.05),
             "P3": bool(all(rd[d]["lam_min"] < -1e-3 for d in (0.01, 0.03, 0.1))),
             "P4": bool(la["sing_ratio_min"] > 1e-6 and la["lam_min_start"] < -1e-5 and (not la["converged"] or la["final"]["max_abs_delta"] < 1e-6)),
             "P5": bool("K" in ints and ints["K"]["max_dev"] > 5),
             "P6": bool("K" in ints and 1 / 3 <= ints["K"]["max_dev"] / ints["R"]["max_dev"] <= 3
                        and kd[ints["K"]["d"]]["lam_min"] >= -1e-6 and rd[ints["K"]["d"]]["lam_min"] < -1e-6)}
    res.update({"g2_max_diff": g2, "gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
