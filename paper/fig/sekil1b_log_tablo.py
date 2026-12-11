"""Şekil 1b / Figure 1b: aynı tablo u = log j, v = log i koordinatlarında."""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N, H = 16, 30
OUT = Path(__file__).resolve().parent
RED, BLUE, GREEN = "#c0392b", "#1f5fa8", "#1e8449"
T = {"en": ("The same table in logarithmic coordinates", "u = log j", "v = log i",
            "fiber M₁₂: the line u + v = log 12", "anti-diagonal A₁₄: now a curve",
            f"hyperbola ij = {H}: the line u + v = log {H}"),
     "tr": ("Aynı tablo logaritmik koordinatlarda", "u = log j", "v = log i",
            "M₁₂ lifi: u + v = log 12 doğrusu", "A₁₄ ters köşegeni: artık bir eğri",
            f"ij = {H} hiperbolü: u + v = log {H} doğrusu")}
L = math.log

for lang in (sys.argv[1:] or ["en", "tr"]):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(8.5, 9))
    for k in range(2, N + 1):
        ax.axvline(L(k), color="#dddddd", lw=0.6, zorder=0); ax.axhline(L(k), color="#dddddd", lw=0.6, zorder=0)
        ax.text(L(k), L(1.62), str(k), ha="center", va="center", fontsize=8.5, fontweight="bold")
        ax.text(L(1.62), L(k), str(k), ha="center", va="center", fontsize=8.5, fontweight="bold")
    for i in range(2, N + 1):
        for j in range(2, N + 1):
            v = i * j
            col = RED if v == 12 else BLUE if i + j == 14 else "black" if v <= H else "#9a9a9a"
            fs = 7.5 if max(i, j) <= 6 else 6 if max(i, j) <= 10 else 5
            ax.text(L(j), L(i), str(v), ha="center", va="center", fontsize=fs, color=col,
                    fontweight="bold" if v == 12 or i + j == 14 else "normal",
                    bbox=dict(boxstyle="round,pad=0.15", fc="#fdecea" if v == 12 else "#e8f0fb" if i + j == 14 else "white",
                              ec="none", alpha=0.9))
    lo, hi = L(1.75), L(N + 0.6)
    for c, col, ls, lab in ((L(12), RED, "-", t[3]), (L(H), GREEN, "--", t[5])):
        ax.plot([lo, c - lo], [c - lo, lo], color=col, lw=1.8, ls=ls, label=lab, zorder=1)
    js = [x / 50 for x in range(100, 601)]
    ax.plot([L(j) for j in js], [L(14 - j) for j in js], color=BLUE, lw=1.8, label=t[4], zorder=1)
    ax.set_xlim(L(1.45), hi); ax.set_ylim(hi, L(1.45)); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xlabel(t[1], fontsize=11); ax.set_ylabel(t[2], fontsize=11); ax.xaxis.set_label_position("top")
    ax.set_title(t[0], fontsize=13, pad=26)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.13), ncol=1, fontsize=10, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / f"figure1b-{lang}.png", dpi=150, bbox_inches="tight", pad_inches=0.2); plt.close(fig)
    print("ok", lang)
