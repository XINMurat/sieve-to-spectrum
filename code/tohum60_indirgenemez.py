"""KS-60: zeros of the element-level series of Z[sqrt(-5)].

F(s) = sum' (x^2 + 5y^2)^(-s) = A + B,
A = zeta(s) L(s, chi_-20),  B = L(s, chi_-4) L(s, chi_5).
Protocol: audit/ks60-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp
import numpy as np

DPS = 25
T0, T1 = 1.0, 200.0
CUTS = [1.0] + [10.0 * k for k in range(1, 21)]
STEP = 0.02
HSTEP = 0.005
CHI4 = [0, 1, 0, -1]
CHI5 = [0, 1, -1, -1, 1]
CHI20 = [CHI4[n % 4] * CHI5[n % 5] for n in range(20)]
NAMES = ("F", "A", "B")
OUT = Path(__file__).resolve().parent.parent / "audit" / "ks60-results"


def AB(s):
    a = mp.zeta(s) * mp.dirichlet(s, CHI20)
    b = mp.dirichlet(s, CHI4) * mp.dirichlet(s, CHI5)
    return a, b


def trio(s):
    a, b = AB(s)
    return (a + b, a, b)


def theta(t):
    s = mp.mpc(0.5, t)
    return t * mp.log(mp.sqrt(20) / (2 * mp.pi)) + mp.im(mp.loggamma(s))


def Z3(t):
    """e^{i theta} * (F, A, B) at 1/2 + it, as complex numbers."""
    e = mp.expjpi(theta(t) / mp.pi)
    return tuple(e * v for v in trio(mp.mpc(0.5, t)))


def cut_args(t):
    """arg of F, A, B at 1/2 + it, followed continuously from sigma = 2."""
    mp.mp.dps = DPS
    t = mp.mpf(t)
    s = mp.mpc(2, t)
    z = mp.zeta(s)
    l20 = mp.dirichlet(s, CHI20)
    l4 = mp.dirichlet(s, CHI4)
    l5 = mp.dirichlet(s, CHI5)
    a, b = z * l20, l4 * l5
    f = a + b
    assert mp.re(f) > 0 and min(mp.re(z), mp.re(l20), mp.re(l4), mp.re(l5)) > 0
    arg = [mp.arg(f), mp.arg(z) + mp.arg(l20), mp.arg(l4) + mp.arg(l5)]
    prev = (f, a, b)
    worst = mp.mpf(0)
    n = int(round(1.5 / HSTEP))
    for k in range(1, n + 1):
        cur = trio(mp.mpc(2 - k * HSTEP, t))
        for i in range(3):
            d = mp.arg(cur[i] / prev[i])
            arg[i] += d
            worst = max(worst, abs(d))
        prev = cur
    return {"t": float(t), "arg": [float(x) for x in arg],
            "theta": float(theta(t)), "max_step": float(worst)}


def line_scan(bounds):
    """Zeros of Z on (t1, t2) for F, A, B: coarse sign changes plus refined close pairs."""
    mp.mp.dps = DPS
    t1, t2 = bounds
    n = int(round((t2 - t1) / STEP))
    ts = [mp.mpf(t1) + (mp.mpf(t2) - t1) * k / n for k in range(n + 1)]
    vals = [Z3(t) for t in ts]
    out = {}
    for i, name in enumerate(NAMES):
        z = [mp.re(v[i]) for v in vals]
        zeros, pairs = [], 0
        for k in range(n):
            if z[k] == 0 or z[k] * z[k + 1] < 0:
                zeros.append(float(mp.findroot(lambda u: mp.re(Z3(u)[i]), (ts[k], ts[k + 1]),
                                               solver="anderson")))
        for k in range(1, n):
            if z[k - 1] * z[k] > 0 and z[k] * z[k + 1] > 0 and abs(z[k]) < abs(z[k - 1]) and abs(z[k]) < abs(z[k + 1]):
                m = 100
                us = [ts[k - 1] + (ts[k + 1] - ts[k - 1]) * j / m for j in range(m + 1)]
                w = [mp.re(Z3(u)[i]) for u in us]
                for j in range(m):
                    if w[j] * w[j + 1] < 0:
                        zeros.append(float((us[j] + us[j + 1]) / 2))
                        pairs += 1
        out[name] = {"zeros": sorted(zeros), "from_refinement": pairs}
    return {"t1": t1, "t2": t2, "counts": out}


def offline_search(bounds):
    """Grid search of |F| in a slice, then root finding from the local minima."""
    mp.mp.dps = DPS
    t1, t2 = bounds
    sig = [0.5 + 0.05 * k for k in range(31)]
    nt = int(round((t2 - t1) / 0.05))
    tt = [t1 + (t2 - t1) * k / nt for k in range(nt + 1)]
    g = np.array([[float(abs(sum(AB(mp.mpc(s, t))))) for t in tt] for s in sig])
    cands = []
    for i in range(len(sig)):
        for j in range(len(tt)):
            nb = g[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2]
            if g[i, j] <= nb.min():
                cands.append((g[i, j], sig[i], tt[j]))
    cands.sort()
    roots = []
    F = lambda s: sum(AB(s))
    for _, s0, t0 in cands[:40]:
        try:
            r = mp.findroot(F, mp.mpc(s0, t0), tol=1e-20, maxsteps=60)
        except Exception:
            continue
        if not (t1 - 0.5 <= mp.im(r) <= t2 + 0.5) or abs(mp.re(r) - 0.5) <= 1e-3:
            continue
        if abs(F(r)) > 1e-15:
            continue
        if all(abs(r - q) > 1e-6 for q in roots):
            roots.append(r)
    res = []
    for r in roots:
        m = 1 - mp.conj(r)
        res.append({"re": float(mp.re(r)), "im": float(mp.im(r)), "absF": float(abs(F(r))),
                    "absF_mirror": float(abs(F(m)))})
    return {"t1": t1, "t2": t2, "roots": sorted(res, key=lambda d: (d["im"], d["re"]))}


def distinct_roots(found):
    """Roots right of the line, each once: neighbouring slices overlap by 0.5 in the search."""
    out = []
    for r in sorted((r for f in found for r in f["roots"]), key=lambda d: d["im"]):
        if all(abs(r["im"] - q["im"]) > 1e-6 or abs(r["re"] - q["re"]) > 1e-6 for q in out):
            out.append(r)
    return out


def p2_verdict(off, roots):
    """Each located root stands for itself and its mirror image."""
    return bool(off == 2 * len(roots) and all(r["absF"] < 1e-15 and r["absF_mirror"] < 1e-15 for r in roots))


def reevaluate():
    """Recompute P2 from the stored results without rerunning; the original verdict is kept."""
    f = OUT / "results.json"
    res = json.loads(f.read_text(encoding="utf-8"))
    roots = distinct_roots(res["off_line_search"])
    per_slice = all(2 * sum(1 for r in roots if s["t1"] <= r["im"] < s["t2"]) == s["F"]["off_line"]
                    for s in res["slices"])
    res["predictions_corrected"] = {"P2": p2_verdict(res["totals"]["F_off_line"], roots),
                                    "distinct_roots_right_of_line": len(roots),
                                    "per_slice_consistent": bool(per_slice),
                                    "note": "P2 as first printed compared 70 zeros with a list of 37 half-plane roots, two of them duplicates"}
    f.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(res["predictions_corrected"])


def gate_identity():
    M = 400
    x = np.arange(-M, M + 1, dtype=float)
    q = x[:, None] ** 2 + 5 * x[None, :] ** 2
    q = q[q > 0]
    rows = []
    for s in (3 + 0j, 2 + 3j):
        lat = np.sum(q ** (-s))
        ms = mp.mpc(s.real, s.imag)
        ab = complex(sum(AB(ms)))
        bound = float(mp.pi / mp.sqrt(5) * mp.mpf(M) ** (2 - 2 * s.real) / abs(ms - 1))
        rows.append({"s": [s.real, s.imag], "lattice": [lat.real, lat.imag], "A_plus_B": [ab.real, ab.imag],
                     "rel_diff": abs(lat - ab) / abs(ab), "tail_bound": bound})
    return rows


def main():
    mp.mp.dps = DPS
    res = {"dps": DPS, "window": [T0, T1], "step": STEP}

    res["G1"] = gate_identity()
    g1 = all(r["rel_diff"] < 1e-4 for r in res["G1"])
    print("G1 identity:", [f"{r['rel_diff']:.2e}" for r in res["G1"]], "pass" if g1 else "FAIL", flush=True)

    g3 = []
    for t in (5, 50, 150):
        for name, v in zip(NAMES, Z3(mp.mpf(t))):
            g3.append({"t": t, "fn": name, "im_over_abs": float(abs(mp.im(v)) / abs(v))})
    res["G3"] = g3
    g3ok = all(r["im_over_abs"] < 1e-15 for r in g3)
    print("G3 reality: max", max(r["im_over_abs"] for r in g3), "pass" if g3ok else "FAIL", flush=True)

    cuts, moved = [], []
    for c in CUTS:
        t = mp.mpf(c)
        for _ in range(5):
            w = [Z3(t + d) for d in (-0.01, 0, 0.01)]
            if all(mp.re(w[0][i]) * mp.re(w[2][i]) > 0 and mp.re(w[0][i]) * mp.re(w[1][i]) > 0 for i in range(3)):
                break
            t += mp.mpf("0.137")
            moved.append([c, float(t)])
        cuts.append(float(t))
    res["cuts"], res["cuts_moved"] = cuts, moved
    slices = list(zip(cuts[:-1], cuts[1:]))

    with Pool(6) as pool:
        ca = pool.map(cut_args, cuts)
        print("cut arguments done; max step", max(c["max_step"] for c in ca), flush=True)
        ls = pool.map(line_scan, slices)
        print("line scans done", flush=True)

        table, deficit = [], []
        for k, (sl, c1, c2) in enumerate(zip(ls, ca[:-1], ca[1:])):
            row = {"t1": sl["t1"], "t2": sl["t2"]}
            for i, name in enumerate(NAMES):
                N = ((c2["theta"] - c1["theta"]) + (c2["arg"][i] - c1["arg"][i])) / np.pi
                on = len(sl["counts"][name]["zeros"])
                row[name] = {"N_raw": N, "N": int(round(N)), "on_line": on, "off_line": int(round(N)) - on,
                             "from_refinement": sl["counts"][name]["from_refinement"]}
            table.append(row)
            if row["F"]["off_line"] > 0:
                deficit.append(slices[k])
            print(f"{sl['t1']:6.1f}-{sl['t2']:6.1f}  " + "  ".join(
                f"{n}: N={row[n]['N_raw']:.3f} on={row[n]['on_line']} off={row[n]['off_line']}" for n in NAMES), flush=True)
        res["slices"] = table
        res["F_zeros_on_line"] = [z for sl in ls for z in sl["counts"]["F"]["zeros"]]

        found = pool.map(offline_search, deficit) if deficit else []
    res["off_line_search"] = found
    roots = distinct_roots(found)

    integer = all(abs(r[n]["N_raw"] - r[n]["N"]) < 0.05 for r in table for n in NAMES)
    g2 = integer and all(r[n]["off_line"] == 0 for r in table for n in ("A", "B"))
    tot = {n: sum(r[n]["N"] for r in table) for n in NAMES}
    on = {n: sum(r[n]["on_line"] for r in table) for n in NAMES}
    off = tot["F"] - on["F"]
    res["totals"] = {"N": tot, "on_line": on, "F_off_line": off, "F_off_line_located": len(roots)}
    res["gates"] = {"G1": bool(g1), "G2": bool(g2), "G3": bool(g3ok), "integer_counts": bool(integer)}
    res["predictions"] = {
        "P1": bool(off >= 2),
        "P2": p2_verdict(off, roots),
        "P3": bool(on["F"] / tot["F"] >= 0.8),
        "P4": bool(all(r["re"] <= 1 for r in roots)),
        "on_line_fraction": on["F"] / tot["F"],
    }
    print("totals", res["totals"])
    print("gates", res["gates"])
    print("predictions", res["predictions"])
    for r in roots:
        print("off-line zero", r)
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(reevaluate() if "--reevaluate" in sys.argv else main())
