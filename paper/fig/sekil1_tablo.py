"""Şekil 1 / Figure 1: 2..16 çarpım tablosu; M_12 lifi, A_14 ters köşegeni, ij = 30 hiperbolü, asal boşluklar."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N, H = 16, 30
OUT = Path(__file__).resolve().parent
lang = sys.argv[1] if len(sys.argv) > 1 else "en"
T = {"en": ("The multiplication table without the factor 1", "cells of the fiber M₁₂ (ij = 12)",
            "cells of the anti-diagonal A₁₄ (i + j = 14)", f"hyperbola ij = {H}: values ≤ {H} lie inside",
            f"Numbers 2…{H}: primes (orange) never appear in the table"),
     "tr": ("1 çarpanı olmadan çarpım tablosu", "M₁₂ lifinin hücreleri (ij = 12)",
            "A₁₄ ters köşegeninin hücreleri (i + j = 14)", f"ij = {H} hiperbolü: {H}'a kadarki değerler içeride",
            f"2…{H} arası sayılar: asallar (turuncu) tabloda hiç görünmez")}[lang]
RED, BLUE, GREEN, ORANGE = "#c0392b", "#1f5fa8", "#1e8449", "#e67e22"

fig = plt.figure(figsize=(8.5, 10.8))
ax = fig.add_axes([0.08, 0.27, 0.88, 0.68])
for i in range(2, N + 1):
    for j in range(2, N + 1):
        v = i * j
        fc = "#fdecea" if v == 12 else "#e8f0fb" if i + j == 14 else "#f4f4f4" if v <= H else "white"
        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fc=fc, ec="#cccccc", lw=0.5))
        col = RED if v == 12 else BLUE if i + j == 14 else "black" if v <= H else "#999999"
        ax.text(j, i, str(v), ha="center", va="center", fontsize=8.5, color=col,
                fontweight="bold" if v == 12 or i + j == 14 else "normal")
xs = [x / 20 for x in range(30, 20 * 15 + 1)]
ax.plot(xs, [H / x for x in xs], color=GREEN, lw=2.2, ls="--")
for k in range(2, N + 1):
    ax.text(k, 1.2, str(k), ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(1.2, k, str(k), ha="center", va="center", fontsize=9, fontweight="bold")
ax.text(N / 2 + 1, 0.55, "j", ha="center", fontsize=11); ax.text(0.5, N / 2 + 1, "i", va="center", fontsize=11)
ax.set_xlim(0.3, N + 0.5); ax.set_ylim(N + 0.5, 0.3); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(T[0], fontsize=13, pad=4)
handles = [plt.Rectangle((0, 0), 1, 1, fc="#fdecea", ec=RED), plt.Rectangle((0, 0), 1, 1, fc="#e8f0fb", ec=BLUE),
           plt.Line2D([], [], color=GREEN, lw=2.2, ls="--")]
fig.legend(handles, T[1:4], loc="center", bbox_to_anchor=(0.52, 0.215), ncol=1, fontsize=10, frameon=False)

bx = fig.add_axes([0.08, 0.04, 0.88, 0.12])
present = {i * j for i in range(2, H) for j in range(2, H)}
for n in range(2, H + 1):
    prime = n not in present
    bx.add_patch(plt.Rectangle((n - 0.45, 0), 0.9, 1, fc=ORANGE if prime else "#eeeeee", ec="none"))
    bx.text(n, 0.5, str(n), ha="center", va="center", fontsize=9, color="white" if prime else "black",
            fontweight="bold" if prime else "normal")
bx.set_xlim(1.4, H + 0.6); bx.set_ylim(0, 1); bx.axis("off"); bx.set_title(T[4], fontsize=11)
fig.savefig(OUT / f"figure1-{lang}.png", dpi=150)
print("ok", lang)
