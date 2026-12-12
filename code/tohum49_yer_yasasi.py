"""KS-49: her yerde tek yasa (U1) ve pürüzsüzlüğün ötesinde ∞ (U2); bkz. audit/ks49-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count  # noqa: E402
OUT = ROOT / "audit" / "ks49-results" / "results.json"
PROT = ROOT / "audit" / "ks49-protocol-2026-12-13.md"
PR = [2, 3, 5, 7, 11, 13, 17, 19]; NS = 400000; B = 10**9
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def collect(triples):
    m = {p: [] for p in PR}; m["inf"] = []
    for a, b, c in triples:
        m["inf"].append(log(c / min(a, b))); t = a * b * c
        for p in PR:
            k = vp(t, p)
            if k: m[p].append(k * log(p))
    return m

def draw(rng, cfun):
    out = []
    while len(out) < NS:
        c = cfun(rng)
        if c < 3: continue
        a = int(rng.integers(1, (c + 1) // 2)); b = c - a
        if a < b and gcd(a, b) == 1: out.append((a, b, c))
    return out

def slope(v):
    v = np.sort(np.array(v)); n = len(v)
    t, idx = np.unique(v, return_index=True); S = 1 - idx / n
    keep = S >= 1e-3; t, S = t[keep][1:], S[keep][1:]
    return float(np.polyfit(t, np.log(S), 1)[0]) if len(t) >= 2 else None

def smooth(B):
    s = [1]
    for p in PR:
        new = []
        for x in s:
            while x <= B: new.append(x); x *= p
        s = new
    return np.array(sorted(s), dtype=np.int64)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    Z, _ = count(PR, B); mo = collect([(x, y, z) for x, y, z in Z])
    m1 = collect(draw(np.random.default_rng(0), lambda g: int(g.integers(3, B + 1))))
    sm = smooth(B); sm = sm[sm >= 3]
    m6 = collect(draw(np.random.default_rng(0), lambda g: int(sm[g.integers(0, len(sm))])))
    keys = PR + ["inf"]
    cv = lambda m: {k: float(np.std(m[k]) / np.mean(m[k])) for k in keys}
    s1 = {k: slope(m1[k]) for k in keys}; so = {k: slope(mo[k]) for k in keys}
    c_obs, c6 = cv(mo), cv(m6); r6 = {k: c_obs[k] - c6[k] for k in keys}
    U1 = all(s is not None and -1.1 <= s <= -0.9 for s in s1.values())
    U2 = all(abs(r6[p]) <= 0.05 for p in PR) and r6["inf"] >= 0.10
    res.update({"n_obs": len(Z), "n_smooth": int(len(sm)), "slopes_N1": s1, "slopes_obs": so,
                "cv_obs": c_obs, "cv_N6": c6, "r_N6": r6, "U1": bool(U1), "U2": bool(U2)})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("slopes_N1", "slopes_obs", "r_N6", "U1", "U2", "n_smooth")}, indent=1, default=str))

if __name__ == "__main__":
    main()
