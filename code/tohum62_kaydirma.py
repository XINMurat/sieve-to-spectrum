"""KS-62: zeros of the Hurwitz zeta function zeta(s, a) as the start a moves to 1.

Protocol: audit/ks62-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp

DPS = 30
A_VALUES = [("0.3", None), ("1/3", None), ("0.4", None), ("0.5", None), ("0.6", None), ("2/3", None),
            ("1/sqrt(2)", None), ("0.75", None), ("0.8", None), ("0.9", None), ("0.95", None),
            ("0.99", None), ("0.999", None), ("1", None)]
BOX = (-1.5, 2.5, 1.0, 60.0)
OUT = Path(__file__).resolve().parent.parent / "audit" / "ks62-results"


def parse(label):
    if label == "1/sqrt(2)":
        return 1 / mp.sqrt(2)
    if "/" in label:
        p, q = label.split("/")
        return mp.mpf(p) / mp.mpf(q)
    return mp.mpf(label)


def boundary_count(a, box):
    """Zeros in the box by the argument principle; edges moved if a step is too large."""
    x0, x1, y0, y1 = [mp.mpf(v) for v in box]
    moved = []
    for _ in range(8):
        corners = [mp.mpc(x0, y0), mp.mpc(x1, y0), mp.mpc(x1, y1), mp.mpc(x0, y1), mp.mpc(x0, y0)]
        total, worst, bad = mp.mpf(0), mp.mpf(0), None
        for e in range(4):
            p, q = corners[e], corners[e + 1]
            n = int(mp.ceil(abs(q - p) / mp.mpf("0.01")))
            prev = mp.zeta(p, a)
            for k in range(1, n + 1):
                cur = mp.zeta(p + (q - p) * k / n, a)
                d = mp.arg(cur / prev)
                total += d
                if abs(d) > worst:
                    worst, bad = abs(d), e
                prev = cur
        if worst <= 1.5:
            return float(total / (2 * mp.pi)), [float(x0), float(x1), float(y0), float(y1)], moved, float(worst)
        sh = mp.mpf("0.0371")
        if bad == 0:
            y0 += sh
        elif bad == 1:
            x1 += sh
        elif bad == 2:
            y1 += sh
        else:
            x0 -= sh
        moved.append(bad)
    raise RuntimeError("boundary could not be placed")


def locate(a, box, h):
    x0, x1, y0, y1 = box
    nx, ny = int(round((x1 - x0) / h)), int(round((y1 - y0) / h))
    g = [[float(abs(mp.zeta(mp.mpc(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny), a)))
          for j in range(ny + 1)] for i in range(nx + 1)]
    roots = []
    f = lambda s: mp.zeta(s, a)
    for i in range(nx + 1):
        for j in range(ny + 1):
            v = g[i][j]
            if all(v <= g[p][q] for p in range(max(i - 1, 0), min(i + 2, nx + 1))
                   for q in range(max(j - 1, 0), min(j + 2, ny + 1))):
                s0 = mp.mpc(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny)
                try:
                    r = mp.findroot(f, s0, tol=1e-24, maxsteps=80)
                except Exception:
                    continue
                if abs(f(r)) > 1e-18:
                    continue
                if not (x0 <= mp.re(r) <= x1 and y0 <= mp.im(r) <= y1):
                    continue
                if all(abs(r - q_) > 1e-8 for q_ in roots):
                    roots.append(r)
    return roots


def run(label):
    mp.mp.dps = DPS
    a = parse(label)
    n_raw, box, moved, worst = boundary_count(a, BOX)
    n = int(round(n_raw))
    roots = locate(a, box, 0.1)
    refined = False
    if len(roots) != n:
        roots = locate(a, box, 0.05)
        refined = True
    roots.sort(key=lambda r: (mp.im(r), mp.re(r)))
    dev = [abs(mp.re(r) - mp.mpf(1) / 2) for r in roots]
    out = {"a": label, "a_value": float(a), "box": box, "edges_moved": moved, "max_boundary_step": worst,
           "N_raw": n_raw, "N": n, "located": len(roots), "refined": refined,
           "on_line": sum(1 for d in dev if d < 1e-8),
           "D": float(sum(dev) / len(dev)) if dev else None,
           "max_re": float(max(mp.re(r) for r in roots)) if roots else None,
           "zeros": [[mp.nstr(mp.re(r), 15), mp.nstr(mp.im(r), 15)] for r in roots]}
    print(f"a={label:10s} N={n_raw:8.4f} located={len(roots):3d} on_line={out['on_line']:3d} "
          f"D={out['D']:.6f} max_re={out['max_re']:.4f}" + (" (refined)" if refined else ""), flush=True)
    return out


def main():
    mp.mp.dps = DPS
    with Pool(6) as pool:
        rows = pool.map(run, [l for l, _ in A_VALUES], chunksize=1)
    by = {r["a"]: r for r in rows}
    Z = lambda r: [mp.mpc(mp.mpf(x), mp.mpf(y)) for x, y in r["zeros"]]

    g3_bad = [r["a"] for r in rows if r["located"] != r["N"] or abs(r["N_raw"] - r["N"]) > 0.05]
    one = by["1"]
    g1 = one["located"] == 13 and one["on_line"] == 13
    half = Z(by["0.5"])
    on = [z for z in half if abs(mp.re(z) - 0.5) < 1e-8]
    off = [z for z in half if abs(mp.re(z) - 0.5) >= 1e-8]
    want = [2 * mp.pi * k / mp.log(2) for k in range(1, 7)]
    g2 = (len(on) == 13 and len(off) == 6 and
          all(abs(mp.re(z)) < 1e-8 and abs(mp.im(z) - w) < 1e-6 for z, w in zip(sorted(off, key=mp.im), want)))

    rho = mp.findroot(mp.zeta, mp.mpc(0.5, 14.13))
    first = rho * mp.zeta(rho + 1) / mp.diff(mp.zeta, rho)
    disp = {}
    for lab in ("0.99", "0.999"):
        z = min(Z(by[lab]), key=lambda w: abs(w - rho))
        disp[lab] = {"measured": float(mp.re(z) - 0.5), "first_order": float(mp.re((parse(lab) - 1) * first)),
                     "zero": [mp.nstr(mp.re(z), 15), mp.nstr(mp.im(z), 15)]}
    ratio = disp["0.99"]["measured"] / disp["0.999"]["measured"]
    p2 = abs(disp["0.999"]["measured"] / disp["0.999"]["first_order"] - 1) < 0.2 and 8 <= ratio <= 12

    others = [r for r in rows if r["a"] not in ("0.5", "1") and r["a"] not in g3_bad]
    p1 = all(r["on_line"] == 0 for r in others)
    seq = [by[l]["D"] for l in ("0.9", "0.95", "0.99", "0.999")]
    p3 = all(seq[i] > seq[i + 1] for i in range(3)) and seq[-1] < 0.05
    labels = [l for l, _ in A_VALUES]
    p4_rows = []
    for lab in ("1/3", "2/3", "0.75"):
        i = labels.index(lab)
        nb = min(by[labels[i - 1]]["D"], by[labels[i + 1]]["D"])
        p4_rows.append({"a": lab, "D": by[lab]["D"], "half_of_smaller_neighbour": nb / 2,
                        "holds": by[lab]["D"] >= nb / 2})
    res = {"dps": DPS, "box": list(BOX), "rows": rows,
           "gates": {"G1": bool(g1), "G2": bool(g2), "G3_failed_for": g3_bad},
           "first_order_coefficient": [float(mp.re(first)), float(mp.im(first))],
           "displacement": disp, "displacement_ratio": float(ratio),
           "P4_detail": p4_rows,
           "predictions": {"P1": bool(p1), "P2": bool(p2), "P3": bool(p3),
                           "P4": bool(all(r["holds"] for r in p4_rows))}}
    print("gates", res["gates"])
    print("displacement", disp, "ratio", float(ratio))
    print("P4", p4_rows)
    print("predictions", res["predictions"])
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
