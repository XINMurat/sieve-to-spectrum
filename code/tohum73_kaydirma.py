"""KS-73: how far one prime can be moved before the Weil form turns negative.

Protocol: audit/ks73-protocol-2026-12-14.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum73_kaydirma.py   ->   audit/ks73-results/results.json
"""
import json
from math import log, pi
from pathlib import Path

import numpy as np

from tohum55_weil_formu import LMAX, OMEGA, TAU, XMAX, atoms, eig, form, freqs, lowner, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks73-results"
PRIMES = (101, 1009, 10007, 100003)
SIZES = (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1)
L = LMAX


def mass(u, c):
    """Form contribution of removing a point mass c at u (adding it back is the negative)."""
    nu, w, _ = freqs(L)
    return lowner(nu, w, *atoms(w, L, np.array([u]), np.array([c])))


def main():
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    G = form(L, weights(np.flatnonzero(sv)))
    lam0 = float(eig(L, G)[0])
    stored = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    w10007 = log(10007) / 10007 ** 0.5
    k = np.arange(1, int(LMAX / log(10007) + 1e-9) + 1)
    nu, w, _ = freqs(L)
    deleted = float(eig(L, G + lowner(nu, w, *atoms(w, L, k * log(10007), log(10007) * 10007.0 ** (-k / 2))))[0])

    def moved(p, du):
        c, u = log(p) / p ** 0.5, log(p)
        return float(eig(L, G + mass(u, c) - mass(u + du, c))[0])

    rows = []
    for p in PRIMES:
        c = log(p) / p ** 0.5
        for label, du in [(f"{s:g}", s) for s in SIZES] + [("+1", log((p + 1) / p)), ("+2", log((p + 2) / p))]:
            lam = moved(p, du)
            rows.append({"p": p, "move": label, "du": du, "w": c, "lam_min": lam, "ratio_first_order": -lam / (c * OMEGA * du),
                         "in_units_of_w": -lam / c})
            print(f"p={p:<7} move {label:>6}  du {du:.3e}  lam_min {lam:+.6e}  -lam/(w Omega du) {rows[-1]['ratio_first_order']:.3f}  -lam/w {-lam / c:.4f}",
                  flush=True)
    get = lambda p, m: next(r for r in rows if r["p"] == p and r["move"] == m)
    slopes = {}
    for p in PRIMES:
        v = [-get(p, m)["lam_min"] for m in ("1e-05", "0.0001", "0.001")]
        slopes[p] = float(np.polyfit(np.log([1e-5, 1e-4, 1e-3]), np.log(v), 1)[0]) if min(v) > 0 else None
    false_prime = float(eig(L, G - mass(log(10008), w10007))[0])
    gates = {"G1": bool(abs(lam0 - stored["A"]["lam_min"][-1]) < 1e-9 and abs(deleted - stored["C_lam_min"]["10007"][-1]) < 1e-9),
             "G2": bool(abs(moved(10007, 0.0) - lam0) < 1e-12), "G3": bool(-2 * w10007 <= false_prime <= -0.5 * w10007)}
    preds = {"P1": bool(all(s is not None and 0.8 <= s <= 1.2 for s in slopes.values())),
             "P2": bool(all(0.2 <= get(p, "0.0001")["ratio_first_order"] <= 2 for p in PRIMES)),
             "P3": bool(all(0.8 <= get(p, "0.1")["in_units_of_w"] <= 2.2 for p in PRIMES)),
             "P4": bool(get(10007, "+2")["lam_min"] < -1e-4), "P5": bool(get(100003, "+1")["lam_min"] < -TAU)}
    res = {"L": L, "omega": OMEGA, "tau": TAU, "pi_over_omega": pi / OMEGA, "lam_unmoved": lam0, "lam_deleted_10007": deleted,
           "lam_false_prime_10008": false_prime, "w_10007": w10007, "slopes": {str(p): s for p, s in slopes.items()}, "rows": rows,
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k2: res[k2] for k2 in ("lam_unmoved", "lam_deleted_10007", "lam_false_prime_10008", "slopes", "gates", "predictions")}))


if __name__ == "__main__":
    main()
