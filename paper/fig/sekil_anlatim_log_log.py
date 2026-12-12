"""Anlatim Sekil I / makale Sekil 9: iki eksen de logaritmik.

h = log(y/x) yatayda, log(z/x) dikeyde. x + y = z, log(z/x) = log(1 + e^h) egrisi olur (toplama tek
bir egri). 2 ve 3'ten yapilmis oranlar icin iki koordinat da u log 2 + v log 3 degerlerini alir
(|u|, |v| <= 12): logaritmik koordinatin sikisan izgarasi. Egri izgara noktalarindan yalnizca dort
kez tam gecer (1+1=2, 1+2=3, 1+3=4, 1+8=9; tam sayilarla denetlenir); 0,004'ten yakin iskalar
ayrica isaretlenir.
"""
from fractions import Fraction
from math import log
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
R = range(-12, 13)
L = {}
for u in R:
    for v in R:
        L[Fraction(2) ** u * Fraction(3) ** v] = u * log(2) + v * log(3)
XW, YW = (-0.5, 3.0), (-0.1, 3.2)
hs = {f: h for f, h in L.items() if XW[0] < h < XW[1]}
ks = {f: k for f, k in L.items() if YW[0] < k < YW[1]}
exact = sorted((h, ks[1 + f]) for f, h in hs.items() if (1 + f) in ks)
assert [(round(a, 6), round(b, 6)) for a, b in exact] == [(round(a, 6), round(b, 6)) for a, b in
        [(0, log(2)), (log(2), log(3)), (log(3), log(4)), (log(8), log(9))]], exact
kv = np.array(sorted(ks.values()))
near = []
for f, h in hs.items():
    c = np.log1p(np.exp(h)); j = np.searchsorted(kv, c)
    for jj in (j - 1, j):
        if 0 <= jj < len(kv) and abs(kv[jj] - c) < 0.004 and (1 + f) not in ks:
            near.append((h, kv[jj]))
T = {"en": ("Both axes logarithmic: multiplication is the grid, addition one curve", "h = log(y/x)",
            "log(z/x)", "x + y = z, i.e. log(z/x) = log(1 + e^h)", "exact hits: 1+1=2, 1+2=3, 1+3=4, 1+8=9",
            "near misses (closer than 0.004): %d", "grid u·log 2 + v·log 3, |u|, |v| ≤ 12"),
     "tr": ("İki eksen de logaritmik: çarpma ızgara, toplama tek bir eğri", "h = log(y/x)",
            "log(z/x)", "x + y = z, yani log(z/x) = log(1 + e^h)", "tam isabet: 1+1=2, 1+2=3, 1+3=4, 1+8=9",
            "ıskalar (0,004'ten yakın): %d", "ızgara u·log 2 + v·log 3, |u|, |v| ≤ 12")}
gx = sorted(hs.values()); gy = sorted(ks.values())
for lang, t in T.items():
    fig, ax = plt.subplots(figsize=(8.5, 6.2))
    G = np.array([(a, b) for a in gx for b in gy])
    ax.scatter(G[:, 0], G[:, 1], s=1.5, color="#c4c4c4", label=t[6])
    h = np.linspace(*XW, 500)
    ax.plot(h, np.log1p(np.exp(h)), color="#1f5fa8", lw=1.6, label=t[3])
    ax.scatter(*zip(*near), s=20, color="#e67e22", zorder=3, label=t[5] % len(near))
    ax.scatter(*zip(*exact), s=65, color="#c0392b", zorder=4, label=t[4])
    ax.set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=XW, ylim=YW)
    ax.title.set_fontsize(11)
    ax.legend(fontsize=8.5, loc="upper left", framealpha=1)
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-log-log-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang, len(near))
