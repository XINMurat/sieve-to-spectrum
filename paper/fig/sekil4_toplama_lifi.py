"""Şekil 4 / Figure 4: (a) Goldbach lifi r(s) ve Hardy–Littlewood ana terimi; (b) r = 1 + ε'da moiré bantları."""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
N = 20000
C2 = 0.6601618158
sv = np.ones(N + 1, dtype=bool); sv[:2] = False
for i in range(2, int(N**0.5) + 1):
    if sv[i]: sv[i * i::i] = False
ind = sv.astype(float)
r = np.rint(np.fft.irfft(np.fft.rfft(ind, 2 * N + 2) ** 2, 2 * N + 2)[: N + 1]).astype(int)
S = np.arange(6, N + 1, 2)
odd_primes = np.flatnonzero(sv)[1:]


def hl(s):
    f = 1.0
    for p in odd_primes:
        if p > s: break
        if s % p == 0: f *= (p - 1) / (p - 2)
    tt = np.linspace(2, s - 2, 400)
    return 2 * C2 * f * np.trapezoid(1 / (np.log(tt) * np.log(s - tt)), tt)


H = np.array([hl(int(s)) for s in S])
q = r[S] / H
print("r/HL, s > 1000: median %.4f, 1-99%% %.3f-%.3f" % (np.median(q[S > 1000]), *np.percentile(q[S > 1000], [1, 99])))
assert r[100] == 12 and r[30] == 6  # 100 = 3+97, 11+89, 17+83, 29+71, 41+59, 47+53 (sıralı: 12)

eps, M = 0.01, 260
I, J = np.meshgrid(np.arange(1, M + 1), np.arange(1, M + 1), indexing="ij")
dev = eps * (I + J - 1) + eps**2
dist = np.abs(dev - np.rint(dev))

T = {"en": ("(a) The Goldbach fiber: G(s) = #{(p, p′) : p + p′ = s}", "even s", "G(s)", "G(s), counted",
            "Hardy–Littlewood prediction", f"(c) Moiré bands at r = 1 + η, η = {eps}", "j", "i",
            "distance of (r+i−1)(r+j−1) − r from the grid", "(b) The same, divided by the Hardy–Littlewood prediction", "G(s) / HL(s)"),
     "tr": ("(a) Goldbach lifi: G(s) = #{(p, p′) : p + p′ = s}", "çift s", "G(s)", "G(s), sayılan",
            "Hardy–Littlewood tahmini", f"(c) r = 1 + η'da moiré bantları, η = {eps}", "j", "i",
            "(r+i−1)(r+j−1) − r'nin ızgaraya uzaklığı", "(b) Aynısı, Hardy–Littlewood tahminine bölünmüş", "G(s) / HL(s)")}
for lang in (sys.argv[1:] or ["en", "tr"]):
    t = T[lang]
    fig, (a, c, b) = plt.subplots(1, 3, figsize=(18, 5.8), gridspec_kw={"width_ratios": [1, 1, 0.95]})
    a.scatter(S, r[S], s=1.2, color="#1f5fa8", alpha=0.6, rasterized=True)
    a.set_title(t[0], fontsize=12); a.set_xlabel(t[1], fontsize=11); a.set_ylabel(t[2], fontsize=11)
    c.scatter(S, r[S] / H, s=1.2, color="#1f5fa8", alpha=0.6, rasterized=True)
    c.axhline(1, color="#e67e22", lw=1.5)
    c.set_ylim(0.6, 1.4); c.set_title(t[9], fontsize=12); c.set_xlabel(t[1], fontsize=11); c.set_ylabel(t[10], fontsize=11)
    im = b.imshow(dist, cmap="Greys_r", origin="upper", extent=(0.5, M + 0.5, M + 0.5, 0.5), vmin=0, vmax=0.5)
    b.set_title(t[5], fontsize=12); b.set_xlabel(t[6], fontsize=11); b.set_ylabel(t[7], fontsize=11)
    cb = fig.colorbar(im, ax=b, fraction=0.046, pad=0.03); cb.set_label(t[8], fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT / f"figure4-{lang}.png", dpi=150); plt.close(fig)
    print("ok", lang)
