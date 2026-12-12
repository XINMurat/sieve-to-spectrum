"""KS-17: zeta sifirlarinin cift korelasyonu ve form faktoru (merdivenin 3. basamagi).

Montgomery (1973) ve Bogomolny-Keating (1996) sonuclarinin bir gosterimi; yeni iddia yok.
Protokol: audit/ks17-protocol-2026-12-12.md. Ciktilar: audit/ks17-results/.
"""
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import mpmath
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audit" / "ks17-results"
OUT.mkdir(parents=True, exist_ok=True)
T = 20000.0
STEP = 0.02
LOW = 1000.0
log = {"utc_start": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "python": sys.version.split()[0], "numpy": np.__version__, "mpmath": mpmath.__version__,
       "platform": platform.platform()}


def say(k, v):
    log[k] = v
    print(k, "=", v, flush=True)


# ---- Riemann-Siegel C0, C1 tablosu (mpmath, yuksek hassasiyet) ----
mpmath.mp.dps = 40


def psi(p):
    return mpmath.cos(2 * mpmath.pi * (p * p - p - mpmath.mpf(1) / 16)) / mpmath.cos(2 * mpmath.pi * p)


PG = np.linspace(0.0, 1.0, 4001)
C0T = np.empty_like(PG)
C1T = np.empty_like(PG)
for k, p in enumerate(PG):
    q = mpmath.mpf(p)
    if abs(p - 0.25) < 1e-9 or abs(p - 0.75) < 1e-9:
        q += mpmath.mpf("1e-20")
    C0T[k] = float(psi(q))
    C1T[k] = float(-mpmath.diff(psi, q, 3) / (96 * mpmath.pi ** 2))
mpmath.mp.dps = 15


def theta(t):
    return t / 2 * np.log(t / (2 * np.pi)) - t / 2 - np.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def Z(t):
    t = np.asarray(t, dtype=float)
    a = np.sqrt(t / (2 * np.pi))
    N = np.floor(a).astype(int)
    p = a - N
    th = theta(t)
    s = np.zeros_like(t)
    for n in range(1, int(N.max()) + 1):
        m = N >= n
        s[m] += np.cos(th[m] - t[m] * np.log(n)) / np.sqrt(n)
    c0 = np.interp(p, PG, C0T)
    c1 = np.interp(p, PG, C1T)
    sign = np.where((N - 1) % 2 == 0, 1.0, -1.0)
    return 2 * s + sign * a ** -0.5 * (c0 + c1 / a)


# ---- G0: alet kapisi ----
rng = np.random.default_rng(1)
tt = rng.uniform(1000, 20000, 200)
ref = np.array([float(mpmath.siegelz(x)) for x in tt])
g0 = float(np.max(np.abs(Z(tt) - ref)))
say("G0_max_abs_err", g0)
if g0 > 1e-4:
    say("STOP", "G0 failed")
    (OUT / "log.json").write_text(json.dumps(log, indent=2))
    sys.exit(1)

# ---- sifirlar ----
grid = np.arange(10.0, T + STEP / 2, STEP)
zs = np.concatenate([Z(grid[i:i + 200000]) for i in range(0, len(grid), 200000)])
idx = np.nonzero(np.sign(zs[:-1]) * np.sign(zs[1:]) < 0)[0]
lo, hi = grid[idx].copy(), grid[idx + 1].copy()
flo = zs[idx].copy()
for _ in range(40):
    mid = (lo + hi) / 2
    fm = Z(mid)
    same = np.sign(fm) == np.sign(flo)
    lo = np.where(same, mid, lo)
    flo = np.where(same, fm, flo)
    hi = np.where(same, hi, mid)
gam = (lo + hi) / 2
low = gam < LOW
gam[low] = [float(mpmath.findroot(mpmath.siegelz, (mpmath.mpf(a) - 0.01, mpmath.mpf(a) + 0.01), solver="anderson"))
            for a in gam[low]]
gam.sort()
np.save(OUT / "zeros.npy", gam)

nT = int(mpmath.nzeros(T))
say("zeros_found", int(len(gam)))
say("N_T_mpmath", nT)
say("G1_pass", len(gam) == nT)
chk = list(range(1, 21)) + list(range(9990, 10001))
err = {n: abs(gam[n - 1] - float(mpmath.zetazero(n).imag)) for n in chk}
e_lo = max(err[n] for n in range(1, 21))
e_hi = max(err[n] for n in range(9990, 10001))
say("G2_err_low", e_lo)
say("G2_err_high", e_hi)
say("G2_pass", bool(e_lo < 1e-6 and e_hi < 1e-4))


# ---- istatistikler ----
def unfold_zeta(g):
    return g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8


def pair_corr(x, umax=3.0, w=0.1):
    x = np.sort(x)
    d = []
    for k in range(1, 15):
        dd = x[k:] - x[:-k]
        d.append(dd[dd <= umax])
    d = np.concatenate(d)
    edges = np.arange(0, umax + w / 2, w)
    h, _ = np.histogram(d, edges)
    c = (edges[:-1] + edges[1:]) / 2
    return c, h / (len(x) * w)


def form_factor(x, h=0.005, tmax=2.5, w=0.05, t0=0.1):
    x = x - x.min()
    L = x.max() + 1
    M = int(2 ** np.ceil(np.log2(L / h)))
    v = np.zeros(M)
    np.add.at(v, np.rint(x / h).astype(int), 1.0)
    F = np.fft.rfft(v)
    tau = np.arange(len(F)) / (M * h)
    K = np.abs(F) ** 2 / len(x)
    edges = np.arange(t0, tmax + w / 2, w)
    c = (edges[:-1] + edges[1:]) / 2
    kb = np.array([K[(tau >= a) & (tau < b)].mean() for a, b in zip(edges[:-1], edges[1:])])
    return c, kb


def gue_pc(u):
    return 1 - np.sinc(u) ** 2


def stats(xs, tag):
    if not isinstance(xs, list):
        xs = [xs]
    pcs = [pair_corr(x) for x in xs]
    ffs = [form_factor(x) for x in xs]
    c, pc = pcs[0][0], np.mean([q[1] for q in pcs], axis=0)
    tc, kb = ffs[0][0], np.mean([q[1] for q in ffs], axis=0)
    r = {"pc_dev_gue": float(np.mean(np.abs(pc - gue_pc(c)))),
         "pc_dev_poisson": float(np.mean(np.abs(pc - 1))),
         "ff_dev": float(np.mean(np.abs(kb - np.minimum(tc, 1)))),
         "ff_plateau_mean": float(kb[(tc >= 1.2) & (tc <= 2.5)].mean())}
    for k, v in r.items():
        say(f"{tag}_{k}", v)
    np.savez(OUT / f"{tag}_curves.npz", pc_u=c, pc=pc, ff_tau=tc, ff=kb)
    return r


# G3: GUE kontrolu, 10 bagimsiz matris (seed 0..9)
n = 2000
R = np.sqrt(2 * n)
ens = []
for seed in range(10):
    rng = np.random.default_rng(seed)
    A = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    lam = np.linalg.eigvalsh((A + A.conj().T) / 2)
    xs = np.clip(lam / R, -1, 1)
    ens.append((n * (0.5 + (xs * np.sqrt(1 - xs ** 2) + np.arcsin(xs)) / np.pi))[500:1500])
g = stats(ens, "gue")
g3 = g["pc_dev_gue"] < 0.06 and g["pc_dev_poisson"] >= 0.15 and g["ff_dev"] < 0.08 and 0.85 <= g["ff_plateau_mean"] <= 1.15
say("G3_pass", bool(g3))

z = stats(unfold_zeta(gam), "zeta")
say("P1_pass", bool(z["pc_dev_gue"] < 0.06 and z["pc_dev_poisson"] >= 0.15))
say("P2_pass", bool(z["ff_dev"] < 0.08 and 0.85 <= z["ff_plateau_mean"] <= 1.15))

log["utc_end"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
log["sha256_script"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
log["sha256_zeros"] = hashlib.sha256((OUT / "zeros.npy").read_bytes()).hexdigest()
(OUT / "log.json").write_text(json.dumps(log, indent=2))
