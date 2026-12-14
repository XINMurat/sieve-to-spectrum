"""KS-70: how many bits of "is n prime" the first N zeros of zeta remove, read against r = T/(pi n).

Protocol: audit/ks70-protocol-2026-12-14.md
Run: python code/tohum70_sifirdan_yer.py   ->   audit/ks70-results/results.json, zeros-2000.json
"""
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks70-results"
NZ, NMIN, NMAX, BLOCK, BINS, SHUFFLES, FLOOR = 2000, 160, 20000, 8, 6, 200, 0.01
BANDS = [(2, 5), (1, 2), (0.5, 1), (0.2, 0.5), (0.1, 0.2), (0.04, 0.1)]
GAMMA1 = 14.134725141734693790
PLANT_SEED, FAKE_SEED, FLIP = 12345, 54321, 0.3


def zero(k):
    import mpmath as mp
    mp.mp.dps = 20
    return float(mp.zetazero(k).imag)


def h2(q):
    return 0.0 if q in (0, 1) else -q * math.log2(q) - (1 - q) * math.log2(1 - q)


def psi(x, gamma):
    """Truncated explicit formula at the points x with the frequencies gamma."""
    lx = np.log(x)
    out = x - math.log(2 * math.pi) - 0.5 * np.log(1 - x ** -2.0)
    for g in np.array_split(gamma, max(1, len(gamma) // 250)):
        term = np.exp(1j * np.outer(lx, g)) / (0.5 + 1j * g)
        out = out - 2 * np.sqrt(x) * term.real.sum(axis=1)
    return out


def attribute(n, gamma):
    x = n.astype(float)
    return (psi(x + 0.5, gamma) - psi(x - 0.5, gamma)) / np.log(x)


def entropy(cell, n_cell, y, train):
    counts = np.bincount(cell[train] * 2 + y[train], minlength=n_cell * 2).reshape(n_cell, 2)
    test = ~train
    return float(-np.log2((counts[cell[test], y[test]] + 1) / (counts[cell[test]].sum(axis=1) + 2)).mean())


def score(binned, n_bins, y, train):
    zero_cell = np.zeros(len(y), dtype=np.int64)
    base = entropy(zero_cell, 1, y, train)
    raw = base - entropy(binned, n_bins, y, train)
    nulls = [base - entropy(binned[np.random.default_rng(s).permutation(len(y))], n_bins, y, train) for s in range(SHUFFLES)]
    net = raw - float(np.mean(nulls))
    return {"base": base, "raw": raw, "null_mean": float(np.mean(nulls)), "null_sd": float(np.std(nulls)), "null_max": max(nulls),
            "net": net, "fraction": net / base, "shows_gain": bool(net >= FLOOR and raw > max(nulls))}


def quantile_bins(a, train):
    edges = np.quantile(a[train], [i / BINS for i in range(1, BINS)])
    return np.searchsorted(edges, a, side="right")


def curve(name, cand, y, a, height):
    """One row per band of r = height / (pi n)."""
    rows = []
    r = height / (math.pi * cand)
    for lo, hi in BANDS:
        m = (r >= lo) & (r < hi)
        if m.sum() < 4 * BLOCK:
            rows.append({"curve": name, "band": [lo, hi], "candidates": int(m.sum()), "skipped": True})
            continue
        yy, aa = y[m], a[m]
        train = (np.arange(m.sum()) // BLOCK) % 2 == 0
        row = {"curve": name, "band": [lo, hi], "candidates": int(m.sum()), "n_range": [int(cand[m].min()), int(cand[m].max())],
               "prime_rate": float(yy.mean()), **score(quantile_bins(aa, train), BINS, yy, train)}
        rows.append(row)
        print(f"{name:10s} r {lo:>4}-{hi:<4} n {row['n_range'][0]:>5}-{row['n_range'][1]:<5} cand {row['candidates']:>4}  base {row['base']:.3f}  "
              f"net {row['net']:+.4f} (null sd {row['null_sd']:.4f})  fraction {row['fraction']:+.3f}  {row['shows_gain']}", flush=True)
    return rows


def main():
    OUT.mkdir(exist_ok=True)
    zfile = OUT / "zeros-2000.json"
    if zfile.exists():
        gamma = np.array(json.loads(zfile.read_text(encoding="utf-8")))
    else:
        with Pool(6) as pool:
            gamma = np.array(pool.map(zero, range(1, NZ + 1), chunksize=20))
        zfile.write_text(json.dumps(gamma.tolist()) + "\n", encoding="utf-8", newline="\n")
    top = float(gamma[-1])
    rvm = top / (2 * math.pi) * math.log(top / (2 * math.pi * math.e)) + 7 / 8
    g1 = abs(gamma[0] - GAMMA1) < 1e-12 and abs(rvm - NZ) <= 1 and bool(np.all(np.diff(gamma) > 0))

    sieve = np.ones(NMAX + 1, dtype=bool); sieve[:2] = False
    for i in range(2, int(NMAX ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    cand = np.array([n for n in range(NMIN, NMAX) if math.gcd(n, 30) == 1])
    y = sieve[cand].astype(np.int64)
    g4 = all(bool(sieve[n]) == all(n % d for d in range(2, math.isqrt(n) + 1)) for n in cand.tolist())

    rows = curve("N=2000", cand, y, attribute(cand, gamma), top)
    rows += curve("N=1000", cand, y, attribute(cand, gamma[:1000]), float(gamma[999]))
    fake = np.sort(np.random.default_rng(FAKE_SEED).uniform(gamma[0], top, NZ))
    rows += curve("false", cand, y, attribute(cand, fake), top)
    plant = (y ^ (np.random.default_rng(PLANT_SEED).random(len(y)) < FLIP)).astype(float)
    rows += curve("planted", cand, y, plant + np.random.default_rng(1).uniform(0, 1e-9, len(y)), top)

    get = lambda c: [r for r in rows if r["curve"] == c]
    main_rows, low = get("N=2000"), get("N=2000")[-1]
    planted_low = get("planted")[-1]
    q = low["prime_rate"]
    planted_formula = h2(0.7 * q + 0.3 * (1 - q)) - h2(0.3)
    gates = {"G1": bool(g1), "G2": bool(planted_low["shows_gain"] and abs(planted_low["net"] - planted_formula) <= 0.03),
             "G3": bool(not any(r.get("shows_gain") for r in get("false"))), "G4": bool(g4)}
    frac = [r["fraction"] for r in main_rows]                      # high r first
    up = frac[::-1]                                                # low r first
    over = [i for i, f in enumerate(up) if f > 0.5]
    both = [(a["fraction"], b["fraction"]) for a, b in zip(main_rows, get("N=1000"))
            if not b.get("skipped") and a["candidates"] >= 100 and b["candidates"] >= 100]
    preds = {"P1": bool(frac[0] >= 0.7), "P2": bool(frac[1] >= 0.4), "P3": bool(frac[5] < 0.05),
             "P4": bool(all(up[i + 1] >= up[i] - 0.05 for i in range(len(up) - 1))),
             "P5": bool(bool(over) and BANDS[::-1][over[0]] in [(0.5, 1), (1, 2)]),
             "P6": bool(all(abs(a - b) <= 0.2 for a, b in both))}
    res = {"zeros": NZ, "top": top, "rvm": rvm, "candidates": int(len(cand)), "planted_formula": planted_formula, "p6_pairs": both,
           "rows": rows, "gates": gates, "predictions": preds}
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"top": top, "rvm": rvm, "planted_formula": planted_formula, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
