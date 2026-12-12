"""KS-44: yerler birbirinin yerine geçebilir mi?; bkz. audit/ks44-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from collections import Counter
from datetime import datetime, timezone
from math import log
from pathlib import Path
import numpy as np
from scipy.stats import ks_2samp
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count  # noqa: E402
from tohum37_f2_uzak_kol import solve, deg  # noqa: E402
from tohum38_sonsuz_yer import pmod  # noqa: E402
OUT = ROOT / "audit" / "ks44-results" / "results.json"
PROT = ROOT / "audit" / "ks44-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def vpi(f, pi):
    k = 0
    while f and pmod(f, pi) == 0:
        # exact division over F2
        q, r = 0, f
        while r and deg(r) >= deg(pi):
            s = deg(r) - deg(pi); q ^= 1 << s; r ^= pi << s
        f = q; k += 1
    return k

def norm(v): v = np.array(v, float); return v / v.mean()

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    PI = [0b10, 0b11, 0b111]
    F, _ = solve(PI, 24); fm = {pi: [] for pi in PI}; finf = []
    for s in F:
        a, b, c = s["abc"]; d = [deg(a), deg(b), deg(c)]
        finf.append(max(d) - min(d))
        for pi in PI:
            k = sum(vpi(x, pi) for x in (a, b, c))
            if k: fm[pi].append(k * deg(pi))
    g1 = Counter(finf) == Counter(fm[0b10]) == Counter(fm[0b11])
    g2p = ks_2samp(norm(finf), norm(fm[0b111])).pvalue
    res["F2"] = {"n": len(F), "inf": dict(Counter(finf)), "t": dict(Counter(fm[0b10])),
                 "t+1": dict(Counter(fm[0b11])), "t2+t+1": dict(Counter(fm[0b111]))}
    res["G1"] = bool(g1); res["G2"] = {"p": float(g2p), "passed": bool(g2p > 0.05)}
    PR = [2, 3, 5, 7, 11, 13]
    Z, _ = count(PR, 10**10); zm = {p: [] for p in PR}; zinf = []
    for x, y, z in Z:
        zinf.append(log(z / min(x, y)))
        for p in PR:
            k = vp(x * y * z, p)
            if k: zm[p].append(k * log(p))
    fin = np.concatenate([norm(zm[p]) for p in PR]); odd = np.concatenate([norm(zm[p]) for p in PR[1:]])
    ge5 = np.concatenate([norm(zm[p]) for p in PR[2:]])
    p1 = ks_2samp(norm(zinf), fin).pvalue; p2 = ks_2samp(norm(zm[2]), odd).pvalue; pc = ks_2samp(norm(zm[3]), ge5).pvalue
    res["Z"] = {"n": len(Z), "counts": {p: len(zm[p]) for p in PR},
                "means": {p: float(np.mean(zm[p])) for p in PR} | {"inf": float(np.mean(zinf))},
                "cv": {p: float(np.std(zm[p]) / np.mean(zm[p])) for p in PR} | {"inf": float(np.std(zinf) / np.mean(zinf))}}
    res.update({"P1_p": float(p1), "P2_p": float(p2), "C_p": float(pc),
                "P1": bool(p1 < 0.01), "P2": bool(p2 < 0.01), "C": bool(pc > 0.05)})
    if not (res["G1"] and res["G2"]["passed"]): v = "no verdict"
    elif not res["C"]: v = "no symmetry, parts not countable (Ç2)"
    elif res["P1"] or res["P2"]: v = "several parts: " + ", ".join(n for n, k in (("∞", res["P1"]), ("2", res["P2"])) if k)
    else: v = "interchangeable (one object)"
    res["verdict"] = v
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("G1", "G2", "P1_p", "P2_p", "C_p", "verdict")}, indent=1))
    print(res["F2"]); print(res["Z"])

if __name__ == "__main__":
    main()
