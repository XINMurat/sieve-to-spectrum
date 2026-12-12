"""KS-53 (gösteri): Gauss eşlemesinin aktarım operatörü; bkz. audit/ks53-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from math import factorial
from pathlib import Path
import mpmath as mp
import numpy as np
from numpy.polynomial import chebyshev as C
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks53-results" / "results.json"
PROT = ROOT / "audit" / "ks53-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
N, J = 40, 14

def setup(M):
    u = np.cos(np.pi * (np.arange(M) + 0.5) / M); x = (u + 1) / 2
    coef = C.chebfit(u, np.eye(M), M - 1)            # column k: Chebyshev series of Lagrange basis l_k
    taylor = np.zeros((J, M))                          # c_{j,k} = l_k^{(j)}(0)/j!, x=0 <-> u=-1
    for j in range(J):
        d = C.chebder(coef, j) if j else coef
        taylor[j] = C.chebval(-1.0, d) * 2.0 ** j / factorial(j)
    return u, x, coef

def L(s, M, cache={}):
    if M not in cache: cache[M] = setup(M)
    u, x, coef = cache[M]
    taylor = cache.setdefault(("t", M), None)
    if taylor is None:
        taylor = np.zeros((J, M))
        for j in range(J):
            d = C.chebder(coef, j) if j else coef
            taylor[j] = C.chebval(-1.0, d) * 2.0 ** j / factorial(j)
        cache[("t", M)] = taylor
    A = np.zeros((M, M), dtype=complex)
    for n in range(1, N + 1):
        w = 1 / (x + n)
        A += (w ** (2 * s))[:, None] * C.chebval(2 * w - 1, coef).T
    H = np.array([[complex(mp.zeta(2 * s + j, xi + N + 1)) for j in range(J)] for xi in x])
    A += H @ taylor
    return A

def main():
    mp.mp.dps = 20
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "N": N, "J": J}
    ev = np.linalg.eigvals(L(1.0, 32)); ev = ev[np.argsort(-np.abs(ev))]
    res["eig_s1"] = [float(e.real) for e in ev[:4]]
    res["G1"] = bool(abs(ev[0] - 1) < 1e-8)
    res["D1"] = bool(abs(ev[1] + 0.3036630029) < 1e-6)
    det = lambda s, M: complex(np.linalg.det(np.eye(M) - L(s, M) @ L(s, M)))
    d32, d40 = det(0.25 + 7j, 32), det(0.25 + 7j, 40)
    res["det_7_M32"], res["det_7_M40"] = abs(d32), abs(d40)
    res["G2"] = bool(abs(abs(d32) - abs(d40)) / abs(d40) < 0.01)
    print({k: res[k] for k in ("eig_s1", "G1", "D1", "det_7_M32", "det_7_M40", "G2")}, flush=True)
    ts = np.round(np.arange(3, 12.0001, 0.02), 4)
    vals = np.array([abs(det(0.25 + 1j * t, 32)) for t in ts])
    mins = [i for i in range(1, len(ts) - 1) if vals[i] < vals[i - 1] and vals[i] < vals[i + 1]]
    mins.sort(key=lambda i: vals[i])
    res["scan"] = {"t": ts.tolist(), "absdet": vals.tolist()}
    res["local_minima"] = [{"t": float(ts[i]), "absdet": float(vals[i])} for i in mins]
    two = sorted(float(ts[i]) for i in mins[:2])
    res["D2"] = bool(len(two) == 2 and abs(two[0] - 7.0673) <= 0.05 and abs(two[1] - 10.5110) <= 0.05)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({"local_minima": res["local_minima"][:6], "D2": res["D2"]})

if __name__ == "__main__":
    main()
