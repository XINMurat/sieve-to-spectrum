"""KS-48: ∞'un konumu taban seçimine ne kadar duyarlı?; bkz. audit/ks48-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count  # noqa: E402
OUT = ROOT / "audit" / "ks48-results" / "results.json"
PROT = ROOT / "audit" / "ks48-protocol-2026-12-13.md"
PR = [2, 3, 5, 7, 11, 13, 17, 19]; NS = 400000
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def null(draw):
    rng = np.random.default_rng(0); m = {p: [] for p in PR}; mi = []; n = 0
    while n < NS:
        a, b, c = draw(rng)
        if a < 1 or a >= b or gcd(a, b) != 1: continue
        n += 1; t = a * b * c; mi.append(log(c / a))
        for p in PR:
            k = vp(t, p)
            if k: m[p].append(k * log(p))
    return {p: float(np.std(m[p]) / np.mean(m[p])) for p in PR}, float(np.std(mi) / np.mean(mi))

def place(obs, oinf, nl, ninf):
    r = {p: obs[p] - nl[p] for p in PR}; ri = oinf - ninf
    ys = [r[p] for p in PR[:6]]; xs = [log(p) for p in PR[:6]]
    mono = all(ys[i] < ys[i + 1] for i in range(5))
    ps = float(np.exp(np.interp(ri, ys, xs))) if mono and ys[0] <= ri <= ys[-1] else None
    return {"r": r, "r_inf": ri, "monotone": mono, "p_star": ps}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    k45 = json.loads((ROOT / "audit/ks45-results/results.json").read_text(encoding="utf-8"))["S8"]
    obs = {int(k): v for k, v in k45["cv"].items()}; oinf = k45["cv_inf"]
    Z, _ = count(PR, 10**9); zs = np.array([z for _, _, z in Z])
    def half(rng, c): return int(rng.integers(1, (c + 1) // 2)) if c >= 3 else 0  # z = 2 (1 + 1): rejected
    D = {
        "N1": lambda g: (lambda c: (lambda a: (a, c - a, c))(half(g, c)))(int(g.integers(3, 10**9 + 1))),
        "N2": lambda g: (lambda c: (lambda a: (a, c - a, c))(half(g, c)))(int(np.exp(g.uniform(log(3), log(1e9))))),
        "N3": lambda g: (lambda c: (lambda a: (a, c - a, c))(int(np.exp(g.uniform(0, log(c / 2))))))(int(g.integers(3, 10**9 + 1))),
        "N4": lambda g: (lambda x, y: (min(x, y), max(x, y), x + y))(int(g.integers(1, 5 * 10**8 + 1)), int(g.integers(1, 5 * 10**8 + 1))),
        "N5": lambda g: (lambda c: (lambda a: (a, c - a, c))(half(g, c)))(int(zs[g.integers(0, len(zs))])),
    }
    out = {}
    for k, d in D.items():
        nl, ni = null(d); out[k] = {"null": nl, "null_inf": ni} | place(obs, oinf, nl, ni)
        print(k, "p*", out[k]["p_star"], "r_inf", round(out[k]["r_inf"], 4), "mono", out[k]["monotone"])
    ps = [v["p_star"] for v in out.values()]
    G = out["N1"]["p_star"] is not None and abs(out["N1"]["p_star"] - 3.0776) < 1e-3
    P1 = all(p is not None and 2.5 <= p <= 4 for p in ps)
    P2 = all(p is not None for p in ps) and max(ps) / min(ps) <= 1.3
    res.update({"baselines": out, "G": bool(G), "P1": bool(P1), "P2": bool(P2), "n_S8": len(Z)})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({"G": G, "P1": P1, "P2": P2})

if __name__ == "__main__":
    main()
