"""KS-76: deleting a prime near the end of the window.

Protocol: audit/ks76-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum76_uc.py   ->   audit/ks76-results/results.json
"""
import json
from math import exp, log
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, XMAX, atoms, form, freqs, lowner, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks76-results"
L = LMAX
ELLS = (0.01, 0.02, 0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.4, 2.0)
EDGE = 990000


def prime_power(n):
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            while n % q == 0:
                n //= q
            return n == 1
    return True


def main():
    nu, w, T = freqs(L)
    M = L * T @ T.T
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    primes = np.flatnonzero(sv)
    G = T @ form(L, weights(primes)) @ T.T
    mass = lambda u, c: T @ lowner(nu, w, *atoms(w, L, np.atleast_1d(np.asarray(u, float)), np.atleast_1d(np.asarray(c, float)))) @ T.T
    low = lambda X: float(sl.eigh(X, M, eigvals_only=True)[0])
    wt = lambda x: log(x) / x ** 0.5
    lam0 = low(G)
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    gates = {"G1": bool(abs(low(G + mass(log(10007), wt(10007))) - k55["C_lam_min"]["10007"][-1]) < 1e-9),
             "G2": bool(abs(lam0 - k55["A"]["lam_min"][-1]) < 1e-9)}
    rows = []
    for ell in ELLS:
        p = int(primes[primes <= XMAX * exp(-ell)][-1])
        assert p * p > XMAX and not prime_power(p + 1)
        c = wt(p)
        d = -low(G + mass(log(p), c)) / c
        f = -low(G - mass(log(p + 1), c)) / c
        rows.append({"ell_target": ell, "p": p, "ell": L - log(p), "w": c, "delete_cost_in_w": d, "false_cost_in_w": f, "difference": d - f})
        print(f"l={ell:<5} p={p}  delete {d:.6f} (1-r {1 - d:.2e})  false {f:.6f}  diff {d - f:+.2e}", flush=True)
    edge = primes[primes > EDGE]
    lam_e = low(G + mass(np.log(edge), np.log(edge) / edge ** 0.5))
    total = float((np.log(edge) / edge ** 0.5).sum())
    print(f"edge: {len(edge)} primes, total weight {total:.3f}, lam_min {lam_e:+.6e}", flush=True)
    get = lambda e: next(r for r in rows if r["ell_target"] == e)
    ds = [r["delete_cost_in_w"] for r in rows]
    preds = {"P1": bool(get(0.05)["delete_cost_in_w"] < 0.05),
             "P2": bool(0.03 <= get(0.1)["delete_cost_in_w"] <= 0.4 and 0.6 <= get(0.2)["delete_cost_in_w"] <= 0.95),
             "P3": bool(all(1 - get(e)["delete_cost_in_w"] < 1e-8 for e in (1.4, 2.0))),
             "P4": bool(all(b >= a - 1e-9 for a, b in zip(ds[:-1], ds[1:]))),
             "P5": bool(any(abs(r["difference"]) > 0.01 for r in rows if r["ell_target"] <= 0.4)),
             "P6": bool(all(abs(get(e)["difference"]) < 1e-8 for e in (1.4, 2.0))),
             "P7": bool(lam0 - lam_e < 1e-2)}
    res = {"L": L, "lam_unmoved": lam0, "rows": rows, "edge": {"from": EDGE, "n_primes": int(len(edge)), "total_weight": total, "lam_min": lam_e},
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
