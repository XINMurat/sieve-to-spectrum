"""KS-47: ∞ rastgele üçlü tabanına karşı; bkz. audit/ks47-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks47-results" / "results.json"
PROT = ROOT / "audit" / "ks47-protocol-2026-12-13.md"
PR = [2, 3, 5, 7, 11, 13, 17, 19]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    k45 = json.loads((ROOT / "audit/ks45-results/results.json").read_text(encoding="utf-8"))["S8"]
    obs = {int(k): v for k, v in k45["cv"].items()}; obs_inf = k45["cv_inf"]
    k46 = json.loads((ROOT / "audit/ks46-results/results.json").read_text(encoding="utf-8"))["null"]
    rng = np.random.default_rng(0); m = {p: [] for p in PR}; minf = []; n = 0
    while n < 400000:
        c = int(rng.integers(3, 10**9 + 1)); a = int(rng.integers(1, (c + 1) // 2)); b = c - a
        if a >= b or gcd(a, b) != 1: continue
        n += 1; t = a * b * c; minf.append(log(c / a))
        for p in PR:
            k = vp(t, p)
            if k: m[p].append(k * log(p))
    null = {p: float(np.std(m[p]) / np.mean(m[p])) for p in PR}
    null_inf = float(np.std(minf) / np.mean(minf))
    G = all(abs(null[p] - k46[str(p)]) < 1e-12 for p in PR)
    r = {p: obs[p] - null[p] for p in PR}; r_inf = obs_inf - null_inf
    P1 = min(r.values()) <= r_inf <= max(r.values())
    xs = [log(p) for p in PR[:6]]; ys = [r[p] for p in PR[:6]]
    if ys[0] <= r_inf <= ys[-1]: pstar = float(np.exp(np.interp(r_inf, ys, xs)))
    else: pstar = None
    P2 = pstar is not None and 2 <= pstar <= 5
    res.update({"obs_inf": obs_inf, "null_inf": null_inf, "r_inf": r_inf, "residual": r, "null": null,
                "G": bool(G), "P1": bool(P1), "P2": bool(P2), "p_star": pstar,
                "where": "below r_2" if r_inf < min(r.values()) else ("above max" if r_inf > max(r.values()) else "inside")})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("obs_inf", "null_inf", "r_inf", "residual", "G", "P1", "P2", "p_star", "where")}, indent=1))

if __name__ == "__main__":
    main()
