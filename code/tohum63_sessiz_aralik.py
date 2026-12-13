"""KS-63: is the quiet set of F_c at c = 1, 2, 3, 4, 7 a point or an interval?

Protocol: audit/ks63-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp

import tohum61_esnetme as m

DPS, STEP, T0, T1 = m.DPS, m.STEP, m.T0, m.T1
OFFSETS = ["0.001", "0.003", "0.01", "0.03", "0.1"]
OUT = Path(__file__).resolve().parent.parent / "audit" / "ks63-results"


def labels():
    out = [(c0, c0, "0", 0) for c0 in "12347"]
    for c0 in "12347":
        for d in OFFSETS:
            for sg in ((1,) if c0 == "1" else (-1, 1)):
                out.append((mp.nstr(mp.mpf(c0) + sg * mp.mpf(d), 8), c0, d, sg))
    return out


def count(job):
    label, c0, delta, sg = job
    mp.mp.dps = DPS
    c = mp.mpf(c0) + sg * mp.mpf(delta)
    cuts, moved = [], []
    for cut in (T0, T1):
        t = mp.mpf(cut)
        for _ in range(5):
            w = [mp.re(m.Zc(t + d, c)) for d in (-0.01, 0, 0.01)]
            if w[0] * w[2] > 0 and w[0] * w[1] > 0:
                break
            t += mp.mpf("0.137")
            moved.append([cut, float(t)])
        cuts.append(t)
    t1, t2 = cuts
    a1, w1 = m.arg_at_half(t1, c)
    a2, w2 = m.arg_at_half(t2, c)
    n_raw = ((m.theta(t2, c) - m.theta(t1, c)) + (a2 - a1)) / mp.pi
    n = int(round((t2 - t1) / STEP))
    ts = [t1 + (t2 - t1) * j / n for j in range(n + 1)]
    z = [mp.re(m.Zc(t, c)) for t in ts]
    zeros, extra, cand = [], 0, []
    for j in range(n):
        if z[j] == 0 or z[j] * z[j + 1] < 0:
            zeros.append(float((ts[j] + ts[j + 1]) / 2))
    for j in range(1, n):
        if z[j - 1] * z[j] > 0 and z[j] * z[j + 1] > 0 and abs(z[j]) < abs(z[j - 1]) and abs(z[j]) < abs(z[j + 1]):
            k = 100
            us = [ts[j - 1] + (ts[j + 1] - ts[j - 1]) * i / k for i in range(k + 1)]
            w = [mp.re(m.Zc(u, c)) for u in us]
            hit = 0
            for i in range(k):
                if w[i] * w[i + 1] < 0:
                    zeros.append(float((us[i] + us[i + 1]) / 2))
                    extra += 1
                    hit += 1
            if not hit:
                i0 = min(range(k + 1), key=lambda i: abs(w[i]))
                cand.append(us[i0])
    located, close_pairs = [], []
    for t in cand:
        try:
            r = mp.findroot(lambda u: m.F(u, c), mp.mpc(0.52, t), tol=1e-18, maxsteps=60)
        except Exception:
            continue
        if abs(mp.im(r) - t) > 0.3:
            continue
        if abs(mp.re(r) - 0.5) > 1e-6:
            p = [float(abs(mp.re(r) - 0.5)), float(mp.im(r))]
            if not any(abs(p[1] - q[1]) < 1e-6 for q in located):
                located.append(p)
        else:
            close_pairs.append(float(mp.im(r)))
    N = int(round(n_raw))
    on = len(zeros) + 2 * len(close_pairs)
    off = N - on
    state = "quiet" if off == 0 else ("loud" if located else "unresolved")
    gaps = sorted(zeros)
    mingap = min((b - a for a, b in zip(gaps, gaps[1:])), default=None)
    out = {"c": label, "c0": c0, "delta": delta, "side": sg, "window": [float(t1), float(t2)], "cuts_moved": moved,
           "N_raw": float(n_raw), "N": N, "on_line": on, "off_line": off, "from_refinement": extra,
           "candidates": len(cand), "located_off_line": located, "close_pairs_on_line": close_pairs,
           "state": state, "min_gap_on_line": mingap, "max_step": float(max(w1, w2))}
    print(f"c={label:8s} N={float(n_raw):7.3f} on={on:3d} off={off:3d} located={len(located)} "
          f"close={len(close_pairs)} {state} mingap={mingap}", flush=True)
    return out


def main():
    jobs = labels()
    with Pool(7) as pool:
        rows = pool.map(count, jobs, chunksize=1)
    by = {(r["c0"], r["delta"], r["side"]): r for r in rows}
    want = {"1": 20, "2": 25, "3": 28, "4": 29, "7": 33}
    g1 = all(by[(c0, "0", 0)]["N"] == n and by[(c0, "0", 0)]["off_line"] == 0 for c0, n in want.items())
    g2 = all(abs(r["N_raw"] - r["N"]) < 0.05 for r in rows)
    sides = [(c0, sg) for c0 in "12347" for sg in ((1,) if c0 == "1" else (-1, 1))]
    st = lambda c0, d, sg: by[(c0, d, sg)]["state"]

    def dstar(c0, sg):
        for d in OFFSETS:
            if st(c0, d, sg) == "loud" or (float(d) > 0.01 and by[(c0, d, sg)]["off_line"] > 0):
                return float(d)
        return 0.3

    ds = {f"{c0}{'+' if sg > 0 else '-'}": dstar(c0, sg) for c0, sg in sides}
    narrow = [v for k, v in ds.items() if k[0] in "34"]
    wide = [v for k, v in ds.items() if k[0] in "12"]
    res = {"dps": DPS, "window": [T0, T1], "offsets": OFFSETS, "rows": rows,
           "gates": {"G1": bool(g1), "G2": bool(g2)}, "delta_star": ds,
           "predictions": {
               "P1": bool(all(st(c0, "0.001", sg) == "quiet" for c0, sg in sides)),
               "P2": bool(st("4", "0.01", 1) == "loud"),
               "P3": bool(st("1", "0.01", 1) == "quiet" and st("2", "0.01", -1) == "quiet" and st("2", "0.01", 1) == "quiet"),
               "P4": bool(max(narrow) <= min(wide)),
               "P5": bool(sum(1 for c0, sg in sides if by[(c0, "0.1", sg)]["off_line"] > 0) >= 6)},
           "unresolved": [r["c"] for r in rows if r["state"] == "unresolved"]}
    print("gates", res["gates"])
    print("delta_star", ds)
    print("predictions", res["predictions"], "unresolved", res["unresolved"])
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
