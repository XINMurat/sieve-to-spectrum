"""KS-38: F2[t] uzerinde sonsuzdaki yer; bkz. audit/ks38-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum37_f2_uzak_kol import solve, deg, IRR  # noqa: E402
OUT = ROOT / "audit" / "ks38-results"
PROT = ROOT / "audit" / "ks38-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
S4 = IRR
S4s = [0b10, 0b11, 0b111, 0b1101]           # t, t+1, t^2+t+1, t^3+t^2+1

def pmod(a, b):
    while a and deg(a) >= deg(b): a ^= b << (deg(a) - deg(b))
    return a

def rev(f, N): return int(format(f, f"0{N + 1}b")[::-1], 2)

def vt(f):
    k = 0
    while f and not f & 1: f >>= 1; k += 1
    return k

def proj(t, P):
    N = max(deg(f) for f in t)
    fin = sum(deg(p) for p in P if any(pmod(f, p) == 0 for f in t))
    inf = int(len({deg(f) for f in t}) > 1)
    return N, fin + inf, inf

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    f = 0b1011011; gate = rev(rev(f, 9), 9) == f and \
        {rev(g, 1) for g in (1, 2, 3)} == {2, 1, 3} and rev(0b1011, 3) == 0b1101
    res["gate"] = bool(gate)
    OUT.mkdir(exist_ok=True)
    if not gate:
        (OUT / "results.json").write_text(json.dumps(res, indent=2)); print(res); return
    A = [s for s in solve(S4, 24)[0] if s["primitive"]]
    B = [s for s in solve(S4s, 24)[0] if s["primitive"]]
    Bset = {frozenset(s["abc"]) for s in B}
    img, rows = set(), []
    P2 = P3 = P4 = True; tight = []
    for s in A:
        t = s["abc"]; N = max(deg(x) for x in t)
        ts = [rev(x, N) for x in t]; img.add(frozenset(ts))
        N1, r1, i1 = proj(t, S4); N2, r2, i2 = proj(ts, S4s)
        P2 &= (N1 / r1 == N2 / r2)
        inf_order = N - min(deg(x) for x in t); t_order = sum(vt(x) for x in ts)
        P3 &= inf_order == t_order
        P4 &= N1 <= r1 - 2
        if N1 == r1 - 2: tight.append((t, i1))
        rows.append({"abc": t, "N": N1, "proj_rad": r1, "inf_divides": bool(i1), "inf_order": inf_order, "t_order_after": t_order})
    P1 = img == Bset and len(A) == len(B)
    res.update({"n_primitive_S4": len(A), "n_primitive_S4star": len(B), "P1": P1, "P2": bool(P2), "P3": bool(P3),
                "P4": bool(P4), "P5": len(tight) > 0, "n_tight": len(tight),
                "tight_with_inf": sum(1 for _, i in tight if i), "rows": rows})
    (OUT / "results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print({k: res[k] for k in ("gate", "n_primitive_S4", "n_primitive_S4star", "P1", "P2", "P3", "P4", "P5", "n_tight", "tight_with_inf")})
    for r in rows: print(r["abc"], r["N"], r["proj_rad"], r["inf_divides"], r["inf_order"], r["t_order_after"])

if __name__ == "__main__":
    main()
