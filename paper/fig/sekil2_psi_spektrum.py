"""Şekil 2 / Figure 2: (ψ(x) − x)/√x hata teriminin u = log x'teki spektrumu; dikey çizgiler zeta sıfırları γ_k."""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N = 10**7
OUT = Path(__file__).resolve().parent
GAMMA = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
T = {"en": ("u = log x", "(ψ(x) − x) / √x", "angular frequency ω (in u = log x)", "amplitude",
            f"Error term of the prime count, 100 ≤ x ≤ 10⁷", "Its spectrum; dashed lines: zeta zeros γ₁…γ₁₀"),
     "tr": ("u = log x", "(ψ(x) − x) / √x", "açısal frekans ω (u = log x'te)", "genlik",
            f"Asal sayımının hata terimi, 100 ≤ x ≤ 10⁷", "Spektrumu; kesikli çizgiler: zeta sıfırları γ₁…γ₁₀")}

s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i * i::i] = False
pr = np.flatnonzero(s)
lam = np.zeros(N + 1)
for p in pr:
    q = int(p)
    while q <= N:
        lam[q] = math.log(p); q *= int(p)
psi = np.cumsum(lam)
u = np.arange(math.log(100), math.log(N), 0.0012)
x = np.exp(u).astype(np.int64)
y = (psi[x] - x) / np.sqrt(x)
g = (y - y.mean()) * np.hanning(len(y))
G = np.abs(np.fft.rfft(g, 2**17)); om = 2 * math.pi * np.fft.rfftfreq(2**17, u[1] - u[0])
m = (om > 5) & (om < 52)

for lang in (sys.argv[1:] or ["en", "tr"]):
    t = T[lang]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 7.5))
    a1.plot(u, y, lw=0.6, color="#1f5fa8")
    a1.axhline(0, color="#888", lw=0.6)
    a1.set_xlabel(t[0], fontsize=11); a1.set_ylabel(t[1], fontsize=11); a1.set_title(t[4], fontsize=12)
    a2.plot(om[m], G[m], lw=1.2, color="#1f5fa8")
    for k, gm in enumerate(GAMMA, 1):
        a2.axvline(gm, color="#c0392b", lw=1, ls="--")
        a2.text(gm, G[m].max() * 1.02, f"γ{k}".translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")),
                ha="center", fontsize=9, color="#c0392b")
    a2.set_ylim(0, G[m].max() * 1.12)
    a2.set_xlabel(t[2], fontsize=11); a2.set_ylabel(t[3], fontsize=11); a2.set_title(t[5], fontsize=12, pad=16)
    fig.tight_layout()
    fig.savefig(OUT / f"figure2-{lang}.png", dpi=150); plt.close(fig)
    print("ok", lang)
