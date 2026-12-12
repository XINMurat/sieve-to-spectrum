"""KS-41: eğriler üzerinde Björner kompleksi; bkz. audit/ks41-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from pathlib import Path
import numpy as np, sympy
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks41-results" / "results.json"
PROT = ROOT / "audit" / "ks41-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
Q = 2; DMAX = 16; LIMIT = 60000
CURVES = {"A1": None, "E1": complex(-1, 1), "E2": complex(0, 2 ** 0.5)}

def N(e, al, free=False):
    if al is None: return Q ** e
    return Q ** e + 1 - (0 if free else round(2 * (al ** e).real))

def P(d, al, free=False):
    s = sum(sympy.mobius(d // e) * N(e, al, free) for e in sympy.divisors(d))
    return s / d if free else s // d

def series(Pd, D, y=None):
    """Σ over squarefree divisors: coefficient array in T (and in number of points if y is None)."""
    poly = np.zeros((D + 1, D + 2)); poly[0, 0] = 1  # [deg, npoints]
    for d in range(1, D + 1):
        for _ in range(int(Pd[d])) if float(Pd[d]).is_integer() else []:
            new = poly.copy(); new[d:, 1:] += poly[:D + 1 - d, :-1]; poly = new
    return poly

def series_gen(Pd, D):
    # works for non-integer P_d: prod (1+yT^d)^{P_d} via log-exp in T, keeping y exactly
    # coefficients c[deg][k]
    from fractions import Fraction  # noqa
    L = np.zeros((D + 1, D + 2))  # log = Σ_d P_d Σ_j (-1)^{j+1} y^j T^{dj}/j
    for d in range(1, D + 1):
        j = 1
        while d * j <= D:
            L[d * j, j] += Pd[d] * (-1) ** (j + 1) / j; j += 1
    # exp in T with y-polynomial coefficients
    E = np.zeros((D + 1, D + 2)); E[0, 0] = 1
    for n in range(1, D + 1):  # n E_n = Σ_m m L_m E_{n-m}
        acc = np.zeros(D + 2)
        for m in range(1, n + 1):
            acc += m * np.convolve(L[m], E[n - m])[:D + 2]
        E[n] = acc / n
    return E

def faces_of(Pd, D):
    verts = [d for d in range(1, D + 1) for _ in range(Pd[d])]
    F = [()]
    def rec(start, cur, deg):
        for i in range(start, len(verts)):
            if deg + verts[i] > D: continue
            f = cur + (i,); F.append(f)
            if len(F) > LIMIT: raise OverflowError
            rec(i + 1, f, deg + verts[i])
    rec(0, (), 0)
    return verts, F

def betti(F):
    byd = {}
    for f in F: byd.setdefault(len(f) - 1, []).append(f)
    idx = {d: {f: i for i, f in enumerate(L)} for d, L in byd.items()}
    top = max(byd); rk = {top + 1: 0, -1: 0}
    for d in range(0, top + 1):
        basis = {}; r = 0
        for f in byd[d]:
            v = 0
            for i in range(len(f)): v |= 1 << idx[d - 1][f[:i] + f[i + 1:]]
            while v:
                h = v.bit_length() - 1
                if h in basis: v ^= basis[h]
                else: basis[h] = v; r += 1; break
        rk[d] = r
    return {d: len(byd[d]) - rk[d] - rk[d + 1] for d in range(-1, top + 1) if len(byd[d]) - rk[d] - rk[d + 1]}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "curves": {}}
    for name, al in CURVES.items():
        Pd = [0] + [P(d, al) for d in range(1, DMAX + 1)]
        Pf = [0] + [P(d, al, True) for d in range(1, DMAX + 1)]
        rows = []
        for D in range(1, DMAX + 1):
            try: verts, F = faces_of(Pd, D)
            except OverflowError: break
            b = betti(F)
            chi = sum((-1) ** (len(f) - 1) for f in F)
            S = series_gen(Pd, D); Sf = series_gen(Pf, D)
            mob = sum(S[d, k] * (-1) ** k for d in range(D + 1) for k in range(D + 2))
            g1 = round(chi) == round(-mob)
            # G2: squarefree divisors of degree exactly D avoiding one degree-1 point: divide by (1+yT)
            def avoid(S):
                A = S.copy()
                for n in range(1, D + 1): A[n, 1:] -= A[n - 1, :-1]
                return A[D]
            av, avf = avoid(S), avoid(Sf)
            pred = {k - 1: int(round(av[k])) for k in range(D + 2) if round(av[k])}
            g2 = pred == b
            rows.append({"D": D, "faces": len(F), "betti": b, "chi": chi, "G1": g1, "G2": g2,
                         "alpha_free": {k - 1: float(avf[k]) for k in range(D + 2) if abs(avf[k]) > 1e-9}})
        P1 = None if al is None else any(abs(r["betti"].get(0, 0) - r["alpha_free"].get(0, 0)) > 1e-9 for r in rows)
        res["curves"][name] = {"P_d": Pd[1:len(rows) + 1], "rows": rows, "P1": P1,
                               "G1": all(r["G1"] for r in rows), "G2": all(r["G2"] for r in rows)}
        print(name, "Dmax", len(rows), "G1", res["curves"][name]["G1"], "G2", res["curves"][name]["G2"], "P1", P1)
        for r in rows[-3:]:
            print("  D", r["D"], "betti", r["betti"], "alpha-free", {k: round(v, 2) for k, v in r["alpha_free"].items()})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")

if __name__ == "__main__":
    main()
