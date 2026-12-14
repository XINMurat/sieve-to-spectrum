"""Sıfırlarda bir sayının okunun ortalama yönü: asal ters bakar, komşuları bakmaz.

Önkayıtsız bir gösterimdir, bir sınama değildir. KS-70'in sakladığı ilk 2000 sıfırı okur (audit/ks70-results/zeros-2000.json).
Her x için m(x) = sıfırlar üzerinden cos(γ·log x) ortalaması. Landau'nun formülü (hafızadan, aranmadı) asal kuvvetlerinde
m(x) ≈ −(T/2πN)·Λ(x)/√x, başka yerde 0 verir.

Üç panel:
  A  90–140 arası: asallarda keskin çukurlar, komşularda sessizlik.
  B  3990–4040 arası: aynı ölçek, çukurlar genişlemiş ve komşulara taşmış.
  C  100–2000 arasındaki bütün sayılar: ölçülen değer, formülün öngördüğüne karşı.

Çalıştırma: python paper/fig/sekil_sifir_yonu.py   ->   paper/fig/sekil-sifir-yonu-tr.png
"""
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED, PRIME, POWER, OTHER, CURVE = "#1f2933", "#6b7785", "#d1495b", "#e0a458", "#5b84b1", "#9aa5b1"

gamma = np.array(json.loads((ROOT / "audit/ks70-results/zeros-2000.json").read_text(encoding="utf-8")))
N, T = len(gamma), float(gamma[-1])
NOISE = 1 / math.sqrt(2 * N)


def is_prime(k):
    return k > 1 and all(k % d for d in range(2, math.isqrt(k) + 1))


def mangoldt(x):
    for p in range(2, x + 1):
        if x % p == 0:
            while x % p == 0:
                x //= p
            return math.log(p) if x == 1 else 0.0
    return 0.0


def mean_cos(x):
    return np.cos(np.outer(np.log(np.atleast_1d(x).astype(float)), gamma)).mean(axis=1)


def landau(x):
    return -(T / (2 * math.pi * N)) * mangoldt(x) / math.sqrt(x)


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


def window(ax, lo, hi, title, note):
    xs = np.linspace(lo, hi, 2400)
    ax.axhspan(-2 * NOISE, 2 * NOISE, color="#f0f2f5", zorder=0)
    ax.axhline(0, color=INK, linewidth=0.7, zorder=1)
    ax.plot(xs, mean_cos(xs), color=CURVE, linewidth=0.9, zorder=2)
    ints = np.arange(lo, hi + 1)
    vals = mean_cos(ints)
    for n, v in zip(ints.tolist(), vals):
        col = PRIME if is_prime(n) else POWER if mangoldt(n) else OTHER
        big = col != OTHER
        ax.plot([n], [v], "o", color=col, markersize=7 if big else 3.6, markeredgecolor="white", markeredgewidth=0.6, zorder=4 if big else 3)
        if big:
            ax.plot([n], [landau(n)], "_", color=INK, markersize=13, markeredgewidth=1.6, zorder=5)
            ax.text(n, v - 0.008, str(n), fontsize=8, color=col, ha="center", va="top")
    ax.set_xlim(lo - 0.8, hi + 0.8); ax.set_ylim(-0.115, 0.05)
    frame(ax)
    ax.set_xlabel("x", color=INK); ax.set_ylabel("sıfırlar üzerinden ortalama yön", color=INK)
    ax.set_title(title, fontsize=12, color=INK)
    ax.text(0.5, -0.17, note, transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")


fig = plt.figure(figsize=(17, 6.4), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.15, 0.9])

window(fig.add_subplot(gs[0]), 90, 140, "A.  100 civarı: asal ters bakıyor, komşuları sessiz",
       "kırmızı: asal  ·  sarı: asal kuvveti (121 = 11², 125 = 5³, 128 = 2⁷)  ·  mavi: öbür sayılar\n"
       "siyah çizgi: formülün öngördüğü  ·  gri bant: rastgele yönlerin ±2 standart sapması")
window(fig.add_subplot(gs[1]), 3990, 4040, "B.  4000 civarı: çukurlar genişlemiş, komşulara taşıyor",
       "aynı 2000 sıfır, aynı düşey ölçek  ·  komşu sayıların okları burada neredeyse aynı yöne bakıyor\n"
       "işaret tek sayıyı gösteremiyor ama “bu civarda asal var” diyor")

ax = fig.add_subplot(gs[2])
xs = np.arange(100, 2001)
m = mean_cos(xs)
pred = np.array([landau(int(x)) for x in xs])
kind = np.array([2 if is_prime(int(x)) else 1 if mangoldt(int(x)) else 0 for x in xs])
ax.axhspan(-2 * NOISE, 2 * NOISE, color="#f0f2f5", zorder=0)
ax.plot([-0.1, 0.005], [-0.1, 0.005], color=INK, linewidth=0.8, linestyle="--", zorder=1)
ax.scatter(pred[kind == 0] + np.random.default_rng(0).uniform(-0.0015, 0.0015, (kind == 0).sum()), m[kind == 0], s=5, color=OTHER, alpha=0.35, zorder=2)
ax.scatter(pred[kind == 1], m[kind == 1], s=28, color=POWER, edgecolor="white", linewidth=0.5, zorder=3)
ax.scatter(pred[kind == 2], m[kind == 2], s=18, color=PRIME, edgecolor="white", linewidth=0.4, zorder=4)
ax.set_xlim(-0.1, 0.006); ax.set_ylim(-0.115, 0.05)
frame(ax)
ax.set_xlabel("formülün öngördüğü", color=INK); ax.set_ylabel("ölçülen ortalama yön", color=INK)
ax.set_title("C.  100–2000: ölçülen, öngörülene karşı", fontsize=12, color=INK)
n_p, n_o = int((kind == 2).sum()), int((kind == 0).sum())
ax.text(0.04, 0.05, f"{n_p} asal: ortalama {m[kind == 2].mean():+.3f}\n{n_o} öbür sayı: ortalama {m[kind == 0].mean():+.3f}".replace(".", ","),
        transform=ax.transAxes, fontsize=9, color=INK, va="bottom")
ax.text(0.5, -0.17, "kesikli çizgi: ölçülen = öngörülen\nsağdaki mavi sütun: öngörüsü 0 olan sayılar\nasal büyüdükçe işaret küçülüyor (log p / √p)",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.05, right=0.99, top=0.93, bottom=0.2, wspace=0.24)
out = OUT / "sekil-sifir-yonu-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name, round(float(np.corrcoef(pred[kind == 2], m[kind == 2])[0, 1]), 3))
