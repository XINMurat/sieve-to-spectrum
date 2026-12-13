"""KS-57: Weil formunun en küçük özvektörü (çok duyarlıklı); bkz. audit/ks57-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy.linalg as sl
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks57-results" / "results.json"
PROT = ROOT / "audit" / "ks57-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
NMAX, OMEGA, TMAX, NZ = 14, 60, 60, 13
POWERS = {2: 2, 3: 3, 4: 2, 5: 5, 7: 7, 8: 2, 9: 3, 11: 11, 13: 13}   # n -> p

def parts():
    """Kutu frekanslarında s(w) parçaları: (im, diag) kutup, arşimet ve her asal kuvvet için ayrı."""
    L = mp.log(NMAX); K = int(mp.ceil(OMEGA * L / (2 * mp.pi)))
    nu = [mp.mpf(j - K) - mp.mpf(1) / 2 for j in range(2 * K + 2)]
    w = [2 * mp.pi * v / L for v in nu]
    cut = mp.linspace(0, L, 9); k = lambda u: mp.exp(u / 2) / (2 * mp.sinh(u))
    cst = -(mp.log(4 * mp.pi) + mp.euler) * L - L * mp.log(mp.tanh(L / 2))
    P = {"pole": [], "arch": [], **{n: [] for n in POWERS}}
    for om in w[K + 1:]:                                    # w > 0; im tek, diag çift
        im = dg = mp.mpf(0)
        for sg in (mp.mpf(1) / 2, -mp.mpf(1) / 2):
            a = mp.mpc(sg, om); e = mp.exp(a * L)
            s = (e - 1) / a; s1 = (e * (a * L - 1) + 1) / a ** 2
            im += s.imag; dg += 2 * (L * s - s1).real
        P["pole"].append((im, dg))
        ia = mp.quadgl(lambda u: mp.sin(om * u) * k(u), cut)
        d0 = mp.quadgl(lambda u: (2 * (L - u) * mp.cos(om * u) - 2 * L * mp.exp(-u / 2)) * k(u), cut)
        P["arch"].append((-ia, cst - d0))
        for n, p in POWERS.items():
            u = mp.log(n); c = mp.log(p) / mp.sqrt(n); e = mp.expj(om * u)
            P[n].append(((c * e).imag, 2 * ((L - u) * c * e).real))
    full = lambda v: ([-x[0] for x in reversed(v)] + [x[0] for x in v], [x[1] for x in reversed(v)] + [x[1] for x in v])
    return L, K, w, {key: full(v) for key, v in P.items()}

def solve(L, K, w, P, drop=()):
    """Çift sektörde (Q, B); en küçük özdeğer ve kutu tabanındaki özvektör katsayıları."""
    n = 2 * K + 2; im = [mp.mpf(0)] * n; dg = [mp.mpf(0)] * n
    for key, (a, b) in P.items():
        if key in drop: continue
        sg = -1 if key in POWERS else 1
        im = [x + sg * y for x, y in zip(im, a)]; dg = [x + sg * y for x, y in zip(dg, b)]
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            G[i, j] = dg[i] if i == j else (-1) ** (i - j) * 2 * (im[j] - im[i]) / (w[i] - w[j])
    T = mp.matrix(n - 1, n)
    for i in range(n - 1): T[i, i] = T[i, i + 1] = mp.mpf(1) / 2
    E = mp.matrix(K + 1, n - 1); E[0, K] = 1
    for k in range(1, K + 1): E[k, K + k] = E[k, K - k] = 1
    A = E * T; Q = A * G * A.T; B = L * (A * A.T)
    C = mp.cholesky(B); Ci = mp.inverse(C); M = Ci * Q * Ci.T
    M = (M + M.T) / 2
    ev, V = mp.eigsy(M)
    i0 = min(range(len(ev)), key=lambda i: ev[i])
    x = Ci.T * V[:, i0]
    return sorted(ev), A.T * x, Q, B, A

def zeros_of(L, w, a):
    """ĝ(t) = sum_nu a_nu L sinc((w_nu + t) L / 2 pi) fonksiyonunun (0.5, TMAX) üzerindeki işaret değişimleri."""
    g = lambda t: mp.fsum(c * mp.sincpi((om + t) * L / (2 * mp.pi)) for c, om in zip(a, w))
    ts = [mp.mpf(50 + j) / 100 for j in range(int((TMAX - 0.5) * 100) + 1)]
    vs = [g(t) for t in ts]; roots = []
    for t0, t1, v0, v1 in zip(ts, ts[1:], vs, vs[1:]):
        if v0 == 0: roots.append(t0)
        elif v0 * v1 < 0:
            try: roots.append(mp.findroot(g, (t0, t1), solver="illinois", tol=mp.mpf(10) ** (-mp.mp.dps + 20), maxsteps=400))
            except Exception: roots.append((t0 + t1) / 2)
    return roots

def read(roots, gam):
    err = [min(abs(r - g) for r in roots) if roots else mp.inf for g in gam]
    return {"n_roots": len(roots), "n_roots_below_35": sum(1 for r in roots if r < 35),
            "roots": [mp.nstr(r, 25) for r in roots], "err": [mp.nstr(e, 6) for e in err]}, err

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "mpmath": mp.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    OUT.parent.mkdir(exist_ok=True)
    mp.mp.dps = 60
    gam60 = [mp.zetazero(n).imag for n in range(1, NZ + 1)]
    mp.mp.dps = 160
    ev160 = solve(*parts())[0]
    mp.mp.dps = 120
    gam = [mp.mpf(g) for g in gam60]
    L, K, w, P = parts()
    ev, a, Q, B, A = solve(L, K, w, P)
    rel = abs(ev[0] - ev160[0]) / abs(ev160[0])
    res["dim_even"] = len(ev); res["lam_M"] = [mp.nstr(x, 8) for x in ev]; res["lam_min_160"] = mp.nstr(ev160[0], 8)
    res["gate_rel"] = mp.nstr(rel, 4); res["G"] = bool(ev[0] > 0 and rel < mp.mpf(10) ** -3)
    print({k: res[k] for k in ("dim_even", "lam_min_160", "gate_rel", "G")}, mp.nstr(ev[0], 8), flush=True)
    if not res["G"]:
        OUT.write_text(json.dumps(res, indent=1), encoding="utf-8"); sys.exit("gate failed; no arm read")
    res["M"], eM = read(zeros_of(L, w, a), gam)
    evC, aC = solve(L, K, w, P, drop=(13,))[:2]
    res["C"], eC = read(zeros_of(L, w, aC), gam); res["lam_min_C"] = mp.nstr(evC[0], 8)
    Qf = np.array([[float(Q[i, j]) for j in range(Q.cols)] for i in range(Q.rows)])
    Bf = np.array([[float(B[i, j]) for j in range(B.cols)] for i in range(B.rows)])
    Af = np.array([[float(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
    lf, Vf = sl.eigh((Qf + Qf.T) / 2, (Bf + Bf.T) / 2)
    res["lam_F"] = lf.tolist()
    res["F"], eF = read(zeros_of(L, w, [mp.mpf(float(x)) for x in Af.T @ Vf[:, 0]]), gam)
    res["R1"] = bool(eM[0] < mp.mpf(10) ** -6)
    res["R2"] = bool(all(e < mp.mpf(10) ** -3 for e in eM[:5]))
    res["R3"] = bool(res["M"]["n_roots_below_35"] == 5)
    res["R4"] = bool(sum(1 for e in eC[:5] if e < mp.mpf(10) ** -3) <= 1)
    res["R5"] = bool(eF[0] >= 10 * eM[0])
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("lam_M", "lam_F")}, indent=1))

if __name__ == "__main__":
    main()
