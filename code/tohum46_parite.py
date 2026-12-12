"""KS-46: KS-45'te 2'nin sapması yapay mı?; bkz. audit/ks46-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from math import gcd, log, sqrt
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks46-results" / "results.json"
PROT = ROOT / "audit" / "ks46-protocol-2026-12-13.md"
PR = [2, 3, 5, 7, 11, 13, 17, 19]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def oddfit(cv):
    lx = np.array([log(p) for p in PR]); y = np.array([cv[p] for p in PR])
    b, a = np.polyfit(lx[1:], y[1:], 1); r = y[1:] - (a + b * lx[1:])
    rms = float(np.sqrt(np.mean(r ** 2))); res2 = float(y[0] - (a + b * lx[0]))
    return {"res2": res2, "rms": rms, "ratio": res2 / rms}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    obs = {int(k): v for k, v in json.loads((ROOT / "audit/ks45-results/results.json").read_text(encoding="utf-8"))["S8"]["cv"].items()}
    rng = np.random.default_rng(0); m = {p: [] for p in PR}; n = 0
    while n < 400000:
        c = int(rng.integers(3, 10**9 + 1)); a = int(rng.integers(1, (c + 1) // 2)); b = c - a
        if a >= b or gcd(a, b) != 1: continue
        n += 1; t = a * b * c
        for p in PR:
            k = vp(t, p)
            if k: m[p].append(k * log(p))
    null = {p: float(np.std(m[p]) / np.mean(m[p])) for p in PR}
    G = all(abs(null[p] - 1 / sqrt(p)) <= 0.1 / sqrt(p) for p in PR)
    N = oddfit(null); r = {p: obs[p] - null[p] for p in PR}; P = oddfit(r)
    res.update({"obs": obs, "null": null, "inv_sqrt_p": {p: 1 / sqrt(p) for p in PR}, "residual": r,
                "G": bool(G), "N": N, "N_holds": bool(abs(N["res2"]) > 2 * N["rms"]),
                "P": P, "artefact": bool(abs(P["res2"]) <= 2 * P["rms"])})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("null", "residual", "G", "N", "N_holds", "P", "artefact")}, indent=1))

if __name__ == "__main__":
    main()
