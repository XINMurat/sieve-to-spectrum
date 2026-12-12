"""KS-37: F2[t] uzerinde uzak kol; bkz. audit/ks37-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import log
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count, rad  # noqa: E402
OUT = ROOT / "audit" / "ks37-results"
PROT = ROOT / "audit" / "ks37-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
IRR = [0b10, 0b11, 0b111, 0b1011]          # t, t+1, t^2+t+1, t^3+t+1
deg = lambda f: f.bit_length() - 1

def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r

def deriv(f):
    r, i = 0, 1
    while (f >> i):
        if (f >> i) & 1 and i % 2 == 1: r |= 1 << (i - 1)
        i += 1
    return r

def sq(f):
    r, i = 0, 0
    while f:
        if f & 1: r |= 1 << (2 * i)
        f >>= 1; i += 1
    return r

def units(P, D):
    U = {1: (0,) * len(P)}
    for j, p in enumerate(P):
        new = {}
        for u, e in U.items():
            v, k = u, 0
            while deg(v) <= D:
                ee = list(e); ee[j] = k; new[v] = tuple(ee)
                v = mul(v, p); k += 1
        U = new
    return U

def solve(P, D):
    U = units(P, D); keys = sorted(U, key=deg); sols = []
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            c = a ^ b
            if c in U and not any(x and y for x, y in zip(U[a], U[b])):
                t = tuple(sorted((a, b, c), key=lambda f: (deg(f), f)))
                sols.append(t)
    sols = sorted(set(sols))
    out = []
    for a, b, c in sols:
        sup = [any(U[f][j] for f in (a, b, c)) for j in range(len(P))]
        dr = sum(deg(p) for p, s in zip(P, sup) if s)
        prim = any(deriv(f) for f in (a, b, c))
        out.append({"abc": [a, b, c], "deg": [deg(a), deg(b), deg(c)], "h": deg(b) - deg(a),
                    "q": deg(c) / dr if dr else 0.0, "deg_rad": dr, "primitive": prim})
    return out, len(U)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    s2, _ = solve(IRR[:2], 12)
    g = [x["abc"] for x in s2]
    gate = [1, 2, 3] in g and deriv(0b1000) == 0b100 and \
        all([sq(f) for f in x] in g for x in g if deg(sq(x[2])) <= 12) and len(g) > 0
    res["gate"] = bool(gate)
    if not gate:
        (OUT / "results.json").write_text(json.dumps(res, indent=2)); print(res); return
    rows = {}; allsol = {}
    for k, D in ((2, 30), (3, 30), (4, 24)):
        S, nu = solve(IRR[:k], D)
        allsol[k] = S
        prim = [x for x in S if x["primitive"]]
        P1 = all(x["q"] < 1 for x in prim)
        primset = {tuple(x["abc"]) for x in prim}
        def is_frob(x):
            t = tuple(x["abc"])
            for _ in range(6):
                if not all((f & 0xAAAAAAAAAAAAAAAA) == 0 for f in t): return False
                # take square root (all exponents even)
                t = tuple(int("".join(reversed(bin(f)[2:][::-1][::2])), 2) for f in t)
                if t in primset: return True
            return False
        P2 = all(is_frob(x) for x in S if x["q"] >= 1)
        degS = sum(deg(p) for p in IRR[:k])
        P3 = all(x["deg"][2] <= degS - 1 for x in prim)
        rows[k] = {"D": D, "units": nu, "solutions": len(S), "primitive": len(prim),
                   "max_h_primitive": max(x["h"] for x in prim), "max_deg_c_primitive": max(x["deg"][2] for x in prim),
                   "deg_prod_S": degS, "max_q_primitive": max(x["q"] for x in prim),
                   "max_q_all": max(x["q"] for x in S), "P1": P1, "P2": P2, "P3": P3}
        print(k, rows[k], flush=True)
    res["rows"] = rows
    res["primitive_k2"] = [x["abc"] for x in allsol[2] if x["primitive"]]
    (OUT / "results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    # figure: Z (KS-36 k=4) vs F2[t] (k=4), h vs quality
    Z, _ = count([2, 3, 5, 7], 10**10)
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 5), sharey=True)
    ax[0].scatter([log(y / x) for x, y, z in Z], [log(z) / log(rad(x * y * z)) for x, y, z in Z], s=22, color="#1f5fa8")
    ax[0].set(title="ℤ, {2, 3, 5, 7}, z ≤ 10¹⁰ (KS-36)", xlabel="h = log(y/x)", ylabel="quality")
    F = allsol[4]
    for pr, col, lab in ((True, "#1f5fa8", "primitive"), (False, "#bbbbbb", "Frobenius copies")):
        xs = [x for x in F if x["primitive"] == pr]
        ax[1].scatter([x["h"] * log(2) for x in xs], [x["q"] for x in xs], s=22, color=col, label=lab)
    ax[1].set(title="𝔽₂[t], {t, t+1, t²+t+1, t³+t+1}, deg ≤ 24", xlabel="h = (deg b − deg a)·log 2")
    for a in ax: a.axhline(1, color="#c0392b", lw=1, ls="--")
    ax[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(OUT / "far_branch_Z_vs_F2.png", dpi=140)
    print(json.dumps({k: {kk: v[kk] for kk in ("primitive", "P1", "P2", "P3", "max_h_primitive", "max_q_primitive", "max_q_all")} for k, v in rows.items()}, indent=1))

if __name__ == "__main__":
    main()
