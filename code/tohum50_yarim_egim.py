"""KS-50: S-birim kuyruk eğimi −½ kararlı mı?; bkz. audit/ks50-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count  # noqa: E402
OUT = ROOT / "audit" / "ks50-results" / "results.json"
PROT = ROOT / "audit" / "ks50-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
P8 = [2, 3, 5, 7, 11, 13, 17, 19]
CONF = [(6, 10**8), (6, 10**9), (6, 10**10), (7, 10**8), (7, 10**9), (8, 10**8), (8, 10**9)]

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def slope(v, smin, minpts=4):
    v = np.sort(np.array(v)); n = len(v)
    t, idx = np.unique(v, return_index=True); S = 1 - idx / n
    keep = S >= smin; t, S = t[keep][1:], S[keep][1:]
    return float(np.polyfit(t, np.log(S), 1)[0]) if len(t) >= minpts else None

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "runs": []}
    k49 = json.loads((ROOT / "audit/ks49-results/results.json").read_text(encoding="utf-8"))["slopes_obs"]
    allv = []; P2 = True; P3 = True; G = None
    for k, B in CONF:
        PR = P8[:k]; Z, _ = count(PR, B)
        m = {p: [] for p in PR}; m["inf"] = []
        for x, y, z in Z:
            m["inf"].append(log(z / min(x, y))); t = x * y * z
            for p in PR:
                e = vp(t, p)
                if e: m[p].append(e * log(p))
        row = {"k": k, "B": B, "n": len(Z)}
        for w, smin in (("short", 1e-2), ("long", 1e-3)):
            s = {str(p): slope(m[p], smin) for p in PR + ["inf"]}
            kept = [v for v in s.values() if v is not None]; allv += kept
            mean = float(np.mean(kept)) if kept else None
            pr = [s[str(p)] for p in PR if s[str(p)] is not None]
            d_inf = (s["inf"] - float(np.mean(pr))) if s["inf"] is not None and pr else None
            P2 &= mean is not None and -0.60 <= mean <= -0.40
            P3 &= d_inf is not None and abs(d_inf) <= 0.15
            row[w] = {"slopes": s, "mean": mean, "inf_minus_primes": d_inf}
            if (k, B, w) == (8, 10**9, "long"):
                # gate uses KS-49's own rule (>= 2 points), not the >= 4 rule of the predictions
                G = all(abs(slope(m[p], 1e-3, 2) - k49[str(p)]) < 1e-9 for p in PR + ["inf"])
        res["runs"].append(row)
        print(k, B, len(Z), {w: (round(row[w]["mean"], 3) if row[w]["mean"] is not None else None,
                                 round(row[w]["inf_minus_primes"], 3) if row[w]["inf_minus_primes"] is not None else None) for w in ("short", "long")}, flush=True)
    P1 = all(-0.70 <= v <= -0.35 for v in allv)
    res.update({"G": bool(G), "P1": bool(P1), "P2": bool(P2), "P3": bool(P3),
                "min_slope": min(allv), "max_slope": max(allv), "n_slopes": len(allv)})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({k: res[k] for k in ("G", "P1", "P2", "P3", "min_slope", "max_slope", "n_slopes")})

if __name__ == "__main__":
    main()
