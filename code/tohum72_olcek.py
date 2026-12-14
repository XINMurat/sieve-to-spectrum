"""KS-72: which variable puts the curves of KS-70 on one line, r = T/(pi n) or q = 2 pi n/(T ln n)?

Protocol: audit/ks72-protocol-2026-12-14.md
Run: python code/tohum72_olcek.py   ->   audit/ks72-results/results.json
"""
import json
import math
from pathlib import Path

import numpy as np

from tohum70_sifirdan_yer import BINS, BLOCK, FAKE_SEED, NMAX, NMIN, attribute, quantile_bins, score

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audit" / "ks72-results"
CURVES = (250, 500, 1000, 2000)
Q_BANDS = [(0.25, 0.5), (0.5, 1), (1, 2), (2, 4), (4, 8)]
R_BANDS = [(0.5, 1), (0.25, 0.5), (0.125, 0.25), (0.0625, 0.125), (0.03125, 0.0625)]
MIN_CAND, LAW, LEVER, SLACK = 150, 0.08, 0.08, 0.03


def band_row(label, var, lo, hi, values, y, a):
    m = (values >= lo) & (values < hi)
    row = {"curve": label, "variable": var, "band": [lo, hi], "candidates": int(m.sum())}
    if m.sum() < 4 * BLOCK:
        return {**row, "skipped": True}
    train = (np.arange(m.sum()) // BLOCK) % 2 == 0
    return {**row, **score(quantile_bins(a[m], train), BINS, y[m], train)}


def spreads(rows, var, bands):
    out = []
    for lo, hi in bands:
        ok = [r for r in rows if r["variable"] == var and r["band"] == [lo, hi] and not r.get("skipped") and r["candidates"] >= MIN_CAND
              and r["curve"] != "false"]
        if len(ok) >= 2:
            f = [r["fraction"] for r in ok]
            out.append({"band": [lo, hi], "curves": [r["curve"] for r in ok], "fractions": f, "spread": max(f) - min(f)})
    return out


def main():
    gamma = np.array(json.loads((ROOT / "audit/ks70-results/zeros-2000.json").read_text(encoding="utf-8")))
    sieve = np.ones(NMAX + 1, dtype=bool); sieve[:2] = False
    for i in range(2, int(NMAX ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    cand = np.array([n for n in range(NMIN, NMAX) if math.gcd(n, 30) == 1])
    y = sieve[cand].astype(np.int64)
    x = cand.astype(float)

    rows = []
    for count in CURVES:
        t = float(gamma[count - 1])
        a = attribute(cand, gamma[:count])
        r, q = t / (math.pi * x), 2 * math.pi * x / (t * np.log(x))
        for var, values, bands in (("q", q, Q_BANDS), ("r", r, R_BANDS)):
            for lo, hi in bands:
                row = band_row(count, var, lo, hi, values, y, a)
                rows.append(row)
                if not row.get("skipped"):
                    print(f"N={count:<5} {var} {lo:>7}-{hi:<7} cand {row['candidates']:>4}  net {row['net']:+.4f} (sd {row['null_sd']:.4f})  "
                          f"fraction {row['fraction']:+.3f}", flush=True)
    top = float(gamma[-1])
    a2000 = attribute(cand, gamma)
    g1 = band_row(2000, "r", 0.04, 0.1, top / (math.pi * x), y, a2000)
    fake = attribute(cand, np.sort(np.random.default_rng(FAKE_SEED).uniform(gamma[0], top, len(gamma))))
    fake_rows = [band_row("false", "q", lo, hi, 2 * math.pi * x / (top * np.log(x)), y, fake) for lo, hi in Q_BANDS]

    sq, sr = spreads(rows, "q", Q_BANDS), spreads(rows, "r", R_BANDS)
    for name, s in (("q", sq), ("r", sr)):
        for b in s:
            print(f"spread {name} {b['band']}: {b['spread']:.3f}  " + ", ".join(f"N={c}: {f:.3f}" for c, f in zip(b["curves"], b["fractions"])))
    mean_q = float(np.mean([b["spread"] for b in sq])) if sq else None
    mean_r = float(np.mean([b["spread"] for b in sr])) if sr else None
    gates = {"G1": bool(round(g1["net"], 4) == 0.1516), "G2": bool(not any(f.get("shows_gain") for f in fake_rows)),
             "G3": bool(len(sq) >= 3 and len(sr) >= 3)}
    main2000 = {tuple(r["band"]): r for r in rows if r["curve"] == 2000 and r["variable"] == "q" and not r.get("skipped")}
    over = [b for b in Q_BANDS[::-1] if tuple(b) in main2000 and main2000[tuple(b)]["fraction"] > 0.5]      # from large q down
    ordered = all(all(b["fractions"][i + 1] >= b["fractions"][i] - SLACK for i in range(len(b["fractions"]) - 1)) for b in sr)
    preds = {"K1": bool(bool(over) and over[0] == (1, 2)), "P1": bool(mean_q is not None and mean_r is not None and mean_q < mean_r),
             "P2": bool(bool(sq) and all(b["spread"] <= LAW for b in sq)), "P3": bool(mean_r is not None and mean_r >= LEVER), "P4": bool(ordered)}
    res = {"curves": list(CURVES), "heights": [float(gamma[c - 1]) for c in CURVES], "rows": rows, "false_rows": fake_rows, "g1_row": g1,
           "spread_q": sq, "spread_r": sr, "mean_spread_q": mean_q, "mean_spread_r": mean_r, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"mean_spread_q": mean_q, "mean_spread_r": mean_r, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
