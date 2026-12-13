"""KS-61: zeros of F_c(s) = sum' (x^2 + c y^2)^(-s) as c moves through the reals.

Protocol: audit/ks61-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp

DPS = 25
T0, T1 = 1.0, 40.0
C_VALUES = ["1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "6.75", "7", "7.25", "7.5", "8"]
STEP = 0.05
HSTEP = 0.01
SEEDS = [("0.9329696974854141", "15.668249531278473"),
         ("0.9376669067003994", "29.983395235155516"),
         ("0.6969270453122914", "36.37406368638513")]
OUT = Path(__file__).resolve().parent.parent / "audit" / "ks61-results"


def sigma(n, z):
    return sum(mp.power(d, z) for d in range(1, n + 1) if n % d == 0)


def F(s, c):
    """Chowla-Selberg expansion of sum' (x^2 + c y^2)^(-s)."""
    t = abs(mp.im(s))
    old = mp.mp.dps
    mp.mp.dps = int(30 + 0.75 * t)
    try:
        k = mp.sqrt(c)
        terms = int((t + 45) / (2 * mp.pi * k)) + 3
        a = 2 * mp.zeta(2 * s) + 2 * k ** (1 - 2 * s) * mp.sqrt(mp.pi) * mp.gamma(s - 0.5) / mp.gamma(s) * mp.zeta(2 * s - 1)
        b = sum(mp.power(n, s - 0.5) * sigma(n, 1 - 2 * s) * mp.besselk(s - 0.5, 2 * mp.pi * n * k)
                for n in range(1, terms + 1))
        v = a + 8 * mp.pi ** s * k ** (0.5 - s) / mp.gamma(s) * b
    finally:
        mp.mp.dps = old
    return +v


def theta(t, c):
    return t * mp.log(mp.sqrt(c) / mp.pi) + mp.im(mp.loggamma(mp.mpc(0.5, t)))


def Zc(t, c):
    return mp.expjpi(theta(t, c) / mp.pi) * F(mp.mpc(0.5, t), c)


def arg_at_half(t, c):
    s = mp.mpc(2, t)
    prev = F(s, c)
    assert mp.re(prev) > 0
    arg, worst = mp.arg(prev), mp.mpf(0)
    n = int(round(1.5 / HSTEP))
    for j in range(1, n + 1):
        cur = F(mp.mpc(2 - j * HSTEP, t), c)
        d = mp.arg(cur / prev)
        arg += d
        worst = max(worst, abs(d))
        prev = cur
    return arg, worst


def count(label):
    mp.mp.dps = DPS
    c = mp.mpf(label)
    cuts, moved = [], []
    for cut in (T0, T1):
        t = mp.mpf(cut)
        for _ in range(5):
            w = [mp.re(Zc(t + d, c)) for d in (-0.01, 0, 0.01)]
            if w[0] * w[2] > 0 and w[0] * w[1] > 0:
                break
            t += mp.mpf("0.137")
            moved.append([cut, float(t)])
        cuts.append(t)
    t1, t2 = cuts
    a1, w1 = arg_at_half(t1, c)
    a2, w2 = arg_at_half(t2, c)
    n_raw = ((theta(t2, c) - theta(t1, c)) + (a2 - a1)) / mp.pi
    n = int(round((t2 - t1) / STEP))
    ts = [t1 + (t2 - t1) * j / n for j in range(n + 1)]
    z = [mp.re(Zc(t, c)) for t in ts]
    zeros, extra = [], 0
    for j in range(n):
        if z[j] == 0 or z[j] * z[j + 1] < 0:
            zeros.append(float((ts[j] + ts[j + 1]) / 2))
    for j in range(1, n):
        if z[j - 1] * z[j] > 0 and z[j] * z[j + 1] > 0 and abs(z[j]) < abs(z[j - 1]) and abs(z[j]) < abs(z[j + 1]):
            m = 100
            us = [ts[j - 1] + (ts[j + 1] - ts[j - 1]) * i / m for i in range(m + 1)]
            w = [mp.re(Zc(u, c)) for u in us]
            for i in range(m):
                if w[i] * w[i + 1] < 0:
                    zeros.append(float((us[i] + us[i + 1]) / 2))
                    extra += 1
    N = int(round(n_raw))
    out = {"c": label, "window": [float(t1), float(t2)], "cuts_moved": moved, "N_raw": float(n_raw), "N": N,
           "on_line": len(zeros), "off_line": N - len(zeros), "from_refinement": extra,
           "max_step": float(max(w1, w2)), "zeros_on_line": sorted(zeros)}
    print(f"c={label:5s} N={float(n_raw):7.3f} on={len(zeros):3d} off={N - len(zeros):3d} "
          f"refined={extra} moved={moved}", flush=True)
    return out


def follow(job):
    """Continue one off-line zero of c = 5 in c, downwards or upwards."""
    mp.mp.dps = DPS
    idx, direction = job
    s = mp.mpc(mp.mpf(SEEDS[idx][0]), mp.mpf(SEEDS[idx][1]))
    step = mp.mpf("-0.02") if direction == "down" else mp.mpf("0.05")
    stop = mp.mpf(4) if direction == "down" else mp.mpf(8)
    c = mp.mpf(5)
    path = [[5.0, float(mp.re(s)), float(mp.im(s))]]
    event = None
    while (c > stop + mp.mpf("1e-9")) if direction == "down" else (c < stop - mp.mpf("1e-9")):
        c += step
        try:
            r = mp.findroot(lambda u: F(u, c), s, tol=1e-18, maxsteps=40)
        except Exception as e:
            event = {"kind": "lost", "c": float(c), "why": str(e)[:80]}
            break
        if abs(r - s) > 1.0:
            event = {"kind": "jumped", "c": float(c), "to": [float(mp.re(r)), float(mp.im(r))]}
            break
        s = r
        path.append([float(c), float(mp.re(s)), float(mp.im(s))])
        if abs(mp.re(s) - 0.5) < 1e-6:
            event = {"kind": "joined_line", "c_bracket": [float(c), float(c - step)], "height": float(mp.im(s))}
            break
        if not (T0 <= mp.im(s) <= T1):
            event = {"kind": "left_window", "c": float(c), "height": float(mp.im(s))}
            break
    print(f"follow zero {idx} {direction}: {event} last={path[-1]}", flush=True)
    return {"zero": idx, "direction": direction, "event": event, "path": path}


def main():
    mp.mp.dps = DPS
    g2 = []
    for lab in ("1.5", "3.5", "6.75"):
        for t in (5, 30):
            v = Zc(mp.mpf(t), mp.mpf(lab))
            g2.append({"c": lab, "t": t, "im_over_abs": float(abs(mp.im(v)) / abs(v))})
    g2ok = all(r["im_over_abs"] < 1e-12 for r in g2)
    print("G2 reality: max", max(r["im_over_abs"] for r in g2), "pass" if g2ok else "FAIL", flush=True)

    jobs = [(i, d) for i in range(3) for d in ("down", "up")]
    with Pool(6) as pool:
        rows = pool.map(count, C_VALUES, chunksize=1)
        paths = pool.map(follow, jobs, chunksize=1)
    by = {r["c"]: r for r in rows}
    g1 = by["5"]["N"] == 31 and by["5"]["on_line"] == 25 and by["5"]["off_line"] == 6
    g3 = all(abs(r["N_raw"] - r["N"]) < 0.05 for r in rows)
    g4 = by["1"]["off_line"] == 0 and by["2"]["off_line"] == 0
    off = {r["c"]: r["off_line"] for r in rows}
    down = [p for p in paths if p["direction"] == "down"]
    res = {"dps": DPS, "window": [T0, T1], "rows": rows, "paths": paths, "G2": g2,
           "gates": {"G1": bool(g1), "G2": bool(g2ok), "G3": bool(g3), "G4": bool(g4)},
           "off_line": off,
           "predictions": {
               "P1": bool(off["3"] == 0 and off["4"] == 0 and off["7"] == 0),
               "P2": bool(off["6"] >= 2 and off["8"] >= 2),
               "P3": bool(off["6.5"] > 0 and off["7.5"] > 0 and off["7"] == 0),
               "P4": bool(off["1.5"] == 0 and off["2.5"] == 0 and off["3.5"] == 0),
               "P5": bool(all(p["event"] and p["event"]["kind"] == "joined_line"
                              and 4 < min(p["event"]["c_bracket"]) and max(p["event"]["c_bracket"]) < 5
                              for p in down))}}
    print("off_line", off)
    print("gates", res["gates"])
    print("predictions", res["predictions"])
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
