"""KS-31: Beurling çarpım tabloları; bkz. audit/ks31-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402
from tohum29_dirichlet_kesit import stat  # noqa: E402
OUT = ROOT / "audit" / "ks31-results" / "results.json"
PROT = ROOT / "audit" / "ks31-protocol-2026-12-12.md"
NMAT = 4000
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def gen_integers(P, X):
    """P artan sırada (float). Çarpımı <= X olan tüm çoklukümeler: (çarpım, üs-tuple'ı)."""
    out = []
    def rec(i, prod, exps):
        out.append((prod, tuple(exps)))
        for j in range(i, len(P)):
            q = prod * P[j]
            if q > X * (1 + 1e-12): break
            exps.append(j); rec(j, q, exps); exps.pop()
    rec(0, 1.0, [])
    return out

def matrix(P):
    X = 4500.0
    while True:
        g = gen_integers(P, X)
        if len(g) >= NMAT: break
        X *= 1.2
    g.sort(key=lambda t: (t[0], t[1]))
    g = g[:NMAT]
    idx = {e: k for k, (_, e) in enumerate(g)}
    D = np.zeros((NMAT, NMAT))
    for b, (_, e) in enumerate(g):
        for j in set(e):
            ex = list(e)
            k = 0
            while j in ex:
                ex.remove(j); k += 1
                a = idx.get(tuple(ex))
                if a is not None:
                    D[a, b] = np.log(P[j])
    npp = sum(1 for _, e in g if len(e) == 1)
    return (D + D.T) / 2, npp

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    sys.setrecursionlimit(10000)
    Greal, npr = matrix([float(p) for p in primes_upto(20000)])
    rr, lr, _, dr = stat(Greal)
    gate = abs(rr - 0.5034560246344355) < 1e-6 and dr == 1469
    res["gate"] = {"rbar": rr, "degenerate": dr, "passed": bool(gate)}
    if not gate:
        OUT.write_text(json.dumps(res, indent=2)); print(res); return
    vals, degs, lms, nps = [], [], [], []
    m = np.arange(2, 20001)
    for s in range(20):
        rng = np.random.default_rng(s)
        P = [float(x) for x in m[rng.random(len(m)) < 1 / np.log(m)]]
        G, npp = matrix(P)
        r, l, _, d = stat(G); vals.append(r); degs.append(d); lms.append(l); nps.append(npp)
        print(s, round(r, 4), d, npp, flush=True)
    v = np.array(vals)
    res.update({"real": {"rbar": rr, "degenerate": dr, "lmax": lr, "pseudo_primes": npr},
                "beurling": {"rbar": vals, "degenerate": degs, "lmax": lms, "pseudo_primes": nps},
                "P1": bool(v.min() <= rr <= v.max()),
                "desc": {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "range": [float(v.min()), float(v.max())],
                         "z": float((rr - v.mean()) / v.std(ddof=1)), "deg_mean": float(np.mean(degs)),
                         "lmax_mean": float(np.mean(lms))}})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "P1", "desc")}, indent=1))

if __name__ == "__main__":
    main()
