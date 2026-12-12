"""Anlatim Sekil J / makale Sekil 13: log-log egrisinin uzak kolu, {2, 3, 5, 7}, z <= 10^10.

Tam isabetler KS-36'nin sayim fonksiyonuyla bulunur (63 tane, assert). Sol: log(z/x) - h.
Sag: kosegene uzaklik log(z/y) log olcekte; egri log(1 + e^-h) ~ e^-h. Renk: abc kalitesi.
"""
import sys
from math import log
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count, rad  # noqa: E402

S, _ = count([2, 3, 5, 7], 10**10)
assert len(S) == 63
Q = lambda t: log(t[2]) / log(rad(t[0] * t[1] * t[2]))
far = max(S, key=lambda t: t[1] / t[0])
assert far == (1, 4374, 4375) and max(S, key=Q) == far
h = np.array([log(y / x) for x, y, z in S]); q = np.array([Q(t) for t in S])
T = {"en": ("{2, 3, 5, 7}: 63 exact hits, z ≤ 10¹⁰", "diagonal log(z/x) = h", "log(1 + e^h): x + y = z",
            "The far branch: the curve hugs the diagonal exponentially", "distance from the diagonal log(1 + e^−h) ≈ e^−h",
            "log(z/y)  (log scale)", "abc quality log c / log rad(abc)"),
     "tr": ("{2, 3, 5, 7}: 63 tam isabet, z ≤ 10¹⁰", "köşegen log(z/x) = h", "log(1 + e^h): x + y = z",
            "Uzak kol: eğri köşegene üstel hızla yapışıyor", "köşegenden uzaklık log(1 + e^−h) ≈ e^−h",
            "log(z/y)  (log ölçek)", "abc kalitesi log c / log rad(abc)")}
H = np.linspace(0, 10, 400)
for lang, t in T.items():
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.4))
    ax[0].plot(H, H, "--", color="#999", lw=1, label=t[1])
    ax[0].plot(H, np.log1p(np.exp(H)), color="#1f5fa8", lw=1.5, label=t[2])
    sc = ax[0].scatter(h, [log(z / x) for x, y, z in S], c=q, cmap="plasma", s=28, zorder=3, vmin=0.4, vmax=1.6)
    ax[0].set(xlabel="h = log(y/x)", ylabel="log(z/x)", title=t[0]); ax[0].legend(fontsize=8, loc="upper left")
    ax[1].semilogy(H, np.log1p(np.exp(-H)), color="#1f5fa8", lw=1.5, label=t[4])
    ax[1].scatter(h, [log(z / y) for x, y, z in S], c=q, cmap="plasma", s=28, zorder=3, vmin=0.4, vmax=1.6)
    for s in S:
        if Q(s) > 1.2:
            ax[1].annotate(f"{s[0]}+{s[1]}={s[2]}", (log(s[1] / s[0]), log(s[2] / s[1])), fontsize=8,
                           xytext=(5, 4), textcoords="offset points")
    ax[1].set(xlabel="h = log(y/x)", ylabel=t[5], title=t[3]); ax[1].legend(fontsize=8, loc="lower left")
    fig.colorbar(sc, ax=ax, label=t[6], shrink=0.85)
    fig.savefig(Path(__file__).resolve().parent / f"explainer-far-branch-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
