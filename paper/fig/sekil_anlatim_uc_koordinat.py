"""Anlatim sayfasi, adim 3: ayni tablo uc koordinatta.

Normal (i, j), logaritmik (log i, log j) ve (s, n) = (i + j, ij). Kirmizi carpma lifi ij = 12,
mavi toplama lifi i + j = 14 (Sekil 1b ile ayni renkler). Son panelde iki lif de duz,
ama hucreler izgara degil: (s, n) yalnizca s^2 - 4n tam kare ise hucredir; kosegen
s^2 = 4n parabolune katlanir; toplama lifi boyunca adimlar n'yi farkli miktarlarda degistirir.
"""
from math import log
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
N, S, M = 13, 14, 12
RED, BLUE, GRAY = "#c0392b", "#1f5fa8", "#9a9a9a"
T = {"en": (("Ordinary coordinates", "grid even; additive straight,\nmultiplicative curved", "i", "j"),
            ("Logarithmic coordinates", "multiplicative straight, additive\ncurved; the grid is squeezed", "log i", "log j"),
            ("(s, n) = (i + j, ij)", "both straight; the cells are\nno longer a grid", "s = i + j", "n = ij"),
            "i + j = 14", "ij = 12", "diagonal → parabola s² = 4n"),
     "tr": (("Normal koordinat", "ızgara düzenli; toplama düz,\nçarpma eğri", "i", "j"),
            ("Logaritmik koordinat", "çarpma düz, toplama eğri;\nızgara sıkışıyor", "log i", "log j"),
            ("(s, n) = (i + j, ij)", "ikisi de düz; hücreler artık\nbir ızgara değil", "s = i + j", "n = ij"),
            "i + j = 14", "ij = 12", "köşegen → parabol s² = 4n")}
maps = [(lambda i, j: i, lambda i, j: j), (lambda i, j: np.log(i), lambda i, j: np.log(j)),
        (lambda i, j: i + j, lambda i, j: i * j)]
for lang, t in T.items():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.6))
    tt = np.linspace(1, N, 400)
    for k, (ax, (X, Y)) in enumerate(zip(axs, maps)):
        I, J = np.meshgrid(np.arange(1, N + 1), np.arange(1, N + 1))
        ax.scatter(X(I, J), Y(I, J), s=9, color=GRAY, zorder=2)
        a = (tt > 0) & (S - tt >= 1) & (S - tt <= N)
        ax.plot(X(tt[a], S - tt[a]), Y(tt[a], S - tt[a]), color=BLUE, lw=2, label=t[3])
        b = (M / tt >= 1)
        ax.plot(X(tt[b], M / tt[b]), Y(tt[b], M / tt[b]), color=RED, lw=2, label=t[4])
        for i in range(1, N + 1):
            for j in range(1, N + 1):
                if i + j == S: ax.scatter(X(i, j), Y(i, j), s=22, color=BLUE, zorder=3)
                if i * j == M: ax.scatter(X(i, j), Y(i, j), s=22, color=RED, zorder=3)
        if k == 2:
            s = np.linspace(2, 2 * N, 200)
            ax.plot(s, s * s / 4, color="#555", lw=1, ls="--", label=t[5])
            ns_ = [i * (S - i) for i in range(1, S // 2 + 1)]
            for a_, b_ in zip(ns_, ns_[1:]):
                ax.annotate(f"+{b_ - a_}", (S, (a_ + b_) / 2), xytext=(6, -3), textcoords="offset points", fontsize=8, color=BLUE)
            ax.set_xlim(0, 21); ax.set_ylim(0, 75)
        ax.set_title(t[k][0], fontsize=11, pad=30)
        ax.text(0.5, 1.01, t[k][1], transform=ax.transAxes, ha="center", va="bottom", fontsize=8.5, color="#444")
        ax.set_xlabel(t[k][2]); ax.set_ylabel(t[k][3])
        ax.legend(fontsize=8, loc=("upper right", "lower left", "upper left")[k])
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-three-coordinates-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
