"""KS-55: asal tarafından Weil formu; bkz. audit/ks55-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import ceil, log, pi, tanh
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy.linalg as sl
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks55-results" / "results.json"
PROT = ROOT / "audit" / "ks55-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
OMEGA, XMAX, NZ = 40.0, 10 ** 6, 400
LMAX = log(XMAX)
LS = [0.6, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, LMAX]
TAU, NEG, EULER = 1e-6, 1e-4, 0.5772156649015329
DELETED, GAMMA0, DELTAS, SEEDS = (2, 101, 10007), 17.0, (0.1, 0.01, 0.001), range(20)

def freqs(L):
    """Kutu üstelleri e_nu(u) = exp(2 pi i nu u / L), nu yarım tamsayı; phi_k = (e_{k-1/2} + e_{k+1/2}) / 2."""
    K = max(2, ceil(OMEGA * L / (2 * pi)))
    nu = np.arange(-K, K + 2) - 0.5
    T = np.zeros((2 * K + 1, 2 * K + 2)); i = np.arange(2 * K + 1); T[i, i] = T[i, i + 1] = 0.5
    return nu, 2 * pi * nu / L, T

def lowner(nu, w, im_s, diag):
    """(0, L] üzerindeki bir ölçünün P + P^H katkısı; s(w) = int e^{iwu} dm."""
    sign = np.where(np.round(nu[:, None] - nu[None, :]).astype(int) % 2 == 0, 1.0, -1.0)
    dw = w[:, None] - w[None, :]; np.fill_diagonal(dw, 1.0)
    G = sign * 2 * (im_s[None, :] - im_s[:, None]) / dw
    np.fill_diagonal(G, diag); return G

def atoms(w, L, u, c):
    m = u <= L + 1e-12; u, c = u[m], c[m]
    im, dg = np.zeros(len(w)), np.zeros(len(w))
    for i, om in enumerate(w):
        e = np.exp(1j * om * u); s, s1 = e @ c, e @ (c * u)
        im[i], dg[i] = s.imag, 2 * (L * s - s1).real
    return im, dg

def pole(w, L):
    im, dg = np.zeros(len(w)), np.zeros(len(w))
    for sg in (0.5, -0.5):
        a = sg + 1j * w
        s = (np.exp(a * L) - 1) / a; s1 = (np.exp(a * L) * (a * L - 1) + 1) / a ** 2
        im += s.imag; dg += 2 * (L * s - s1).real
    return im, dg

def arch(w, L):
    edges = np.linspace(0, L, max(8, ceil(L / 0.02)) + 1); h = np.diff(edges)[:, None]
    x, wt = np.polynomial.legendre.leggauss(8)
    u = (edges[:-1, None] + (x + 1) / 2 * h).ravel(); q = (wt / 2 * h).ravel()
    k = np.exp(u / 2) / (2 * np.sinh(u))
    im = np.array([np.sum(np.sin(om * u) * k * q) for om in w])
    d0 = np.array([np.sum((2 * (L - u) * np.cos(om * u) - 2 * L * np.exp(-u / 2)) * k * q) for om in w])
    return -im, -(log(4 * pi) + EULER) * L - (d0 + L * log(tanh(L / 2)))

def weights(ns):
    """n in ns 'asal' sayılır: n^k <= XMAX kuvvetlerinde log n / n^{k/2}."""
    us, cs = [], []; cur = ns.astype(float); k = 1; base = ns.astype(float)
    while len(base):
        us.append(k * np.log(base)); cs.append(np.log(base) / cur ** 0.5)
        k += 1; keep = cur * base <= XMAX; base = base[keep]; cur = cur[keep] * base
    return np.concatenate(us), np.concatenate(cs)

def form(L, uc):
    nu, w, T = freqs(L)
    ip, dp = pole(w, L); ia, da = arch(w, L); im, dm = atoms(w, L, *uc)
    return lowner(nu, w, ip - im + ia, dp - dm + da)

def zero_side(L, gam):
    nu, w, T = freqs(L); G = 0
    for sg in (1, -1):
        V = L * np.sinc((w[None, :] + sg * gam[:, None]) * L / (2 * pi)); G = G + V.T @ V
    return G

def quartet(L, delta):
    nu, w, T = freqs(L); G = 0
    for g0 in (GAMMA0, -GAMMA0):
        t = w + g0 + 1j * delta; e = 2 * np.sin(t * L / 2) / t; G = G + 2 * np.outer(e, e).real
    return G

def eig(L, G):
    nu, w, T = freqs(L)
    return sl.eigh(T @ G @ T.T, L * T @ T.T, eigvals_only=True)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)),
           "L": LS, "tau": TAU, "neg": NEG}
    OUT.parent.mkdir(exist_ok=True)
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    primes = np.flatnonzero(sv); real = weights(primes)
    mp.mp.dps = 15
    gam = np.array([float(mp.zetazero(n).imag) for n in range(1, NZ + 1)])
    G = {L: form(L, real) for L in LS}
    gate = [float(np.abs(eig(L, G[L] - zero_side(L, gam))).max()) for L in LS]
    res["gate"] = gate; res["G"] = bool(max(gate) < 1e-4)
    print({"gate": gate, "G": res["G"]}, flush=True)
    if not res["G"]:
        OUT.write_text(json.dumps(res, indent=1), encoding="utf-8"); sys.exit("gate failed; no arm computed")
    lam = {L: eig(L, G[L]) for L in LS}
    A = [float(lam[L][0]) for L in LS]
    res["A"] = {"lam_min": A, "n_below_tau": [int((lam[L] < TAU).sum()) for L in LS], "dim": [len(lam[L]) for L in LS]}
    res["A1"] = bool(min(A) >= -TAU); res["A2"] = bool(A[0] > TAU)
    n = np.arange(3, XMAX + 1); cr = []
    for sd in SEEDS:
        uc = weights(n[np.random.default_rng(sd).random(len(n)) < 1 / np.log(n)])
        cr.append([float(eig(L, form(L, uc))[0]) for L in LS])
    cr = np.array(cr); res["B_lam_min"] = cr.tolist()
    res["B"] = bool((cr[:, [i for i, L in enumerate(LS) if L >= 8]] < -1).all())
    C = {}
    for p in DELETED:
        k = np.arange(1, int(LMAX / log(p) + 1e-9) + 1)
        C[p] = [float(eig(L, G[L] + lowner(*freqs(L)[:2], *atoms(freqs(L)[1], L, k * log(p), log(p) * p ** (-k / 2))))[0])
                for L in LS]
    res["C_lam_min"] = {str(p): v for p, v in C.items()}
    res["C1"] = bool(-0.58 <= C[2][-1] <= -0.45); res["C2"] = bool(-0.75 <= C[101][-1] <= -0.45)
    res["C3"] = bool(-0.10 <= C[10007][-1] <= -0.04 and C[10007][LS.index(12.0)] < -NEG)
    D = {d: [float(eig(L, G[L] + quartet(L, d))[0]) for L in LS] for d in DELTAS}
    res["D_lam_min"] = {str(d): v for d, v in D.items()}
    res["D1"] = bool(all(v < -NEG for L, v in zip(LS, D[0.1]) if L >= 4))
    r = D[0.01][-1] / D[0.001][-1]; res["D2_log10_ratio"] = float(np.log10(r)) if r > 0 else None
    res["D2"] = bool(r > 0 and 1.8 <= np.log10(r) <= 2.2)
    idx = [i for i, L in enumerate(LS) if L >= 8]; v = np.array([D[0.01][i] for i in idx])
    sl3 = float(np.polyfit(np.log([LS[i] for i in idx]), np.log(-v), 1)[0]) if (v < 0).all() else None
    res["D3_slope"] = sl3; res["D3"] = bool(sl3 is not None and 2.5 <= sl3 <= 4.0)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in res if k not in ("B_lam_min",)}, indent=1))
    print("B median by L:", np.median(cr, axis=0).round(3).tolist())

if __name__ == "__main__":
    main()
