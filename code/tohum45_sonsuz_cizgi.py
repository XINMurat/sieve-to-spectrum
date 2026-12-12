"""KS-45: ∞ sonlu yerlerin çizgisine düşer mi?; bkz. audit/ks45-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count  # noqa: E402
OUT = ROOT / "audit" / "ks45-results" / "results.json"
PROT = ROOT / "audit" / "ks45-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def stats(PR, B):
    Z, _ = count(PR, B); m = {p: [] for p in PR}; inf = []
    for x, y, z in Z:
        inf.append(log(z / min(x, y)))
        for p in PR:
            k = vp(x * y * z, p)
            if k: m[p].append(k * log(p))
    cv = {p: float(np.std(m[p]) / np.mean(m[p])) for p in PR}
    cvi = float(np.std(inf) / np.mean(inf))
    lx = np.array([log(p) for p in PR]); ly = np.array([cv[p] for p in PR])
    b, a = np.polyfit(lx, ly, 1); r2 = 1 - np.sum((ly - (a + b * lx)) ** 2) / np.sum((ly - ly.mean()) ** 2)
    bo, ao = np.polyfit(lx[1:], ly[1:], 1); ro = ly[1:] - (ao + bo * lx[1:])
    rms = float(np.sqrt(np.mean(ro ** 2))); r2nd = float(ly[0] - (ao + bo * lx[0]))
    return {"n": len(Z), "cv": cv, "cv_inf": cvi, "slope": float(b), "intercept": float(a), "R2": float(r2),
            "p_star": float(np.exp((cvi - a) / b)), "res_2_oddfit": r2nd, "rms_odd": rms}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    s8 = stats([2, 3, 5, 7, 11, 13, 17, 19], 10**9); s7 = stats([2, 3, 5, 7, 11, 13, 17], 10**9)
    res.update({"S8": s8, "S7_replication": s7, "G": s8["R2"] >= 0.9,
                "P1": 2 <= s8["p_star"] <= 3, "P2": abs(s8["res_2_oddfit"]) <= 2 * s8["rms_odd"]})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, indent=1, default=str))

if __name__ == "__main__":
    main()
