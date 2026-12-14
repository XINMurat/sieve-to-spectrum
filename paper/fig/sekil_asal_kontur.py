"""Asallar yükselti haritasında ve N kesitinde (audit/kiyas-2026-12-14-toplam-yigini.md).

Üç panel:
  A  yükselti haritası: mn = c eğrileri. Bileşik c'nin eğrisi içerideki kafes noktalarından geçer; asal c'nin eğrisi
     yalnız iki kenara (1, c) ve (c, 1) değer. Gölgeli bölge mn ≤ N.
  B  aynı kesit üç boyutta: z = N düzleminin altında kalan sütunlar dolu, üstündekiler saydam.
  C  yükseklik eksenine izdüşüm: her c ≤ N için eğrisinin içeride kaç kafes noktasından geçtiği, yani d(c) − 2.
     Sıfır olanlar asallardır.

Çalıştırma: python paper/fig/sekil_asal_kontur.py   ->   paper/fig/sekil-asal-kontur-tr.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
N = 30                                     # kesit: mn ≤ N
K = 7                                      # üç boyutlu panelin kenarı
INK, MUTED, GRID = "#1f2933", "#6b7785", "#e6e9ed"
INNER, PRIME, EDGE, OVER = "#5b84b1", "#d1495b", "#9aa5b1", "#cfd6de"


def is_prime(c):
    return c > 1 and all(c % k for k in range(2, int(c ** 0.5) + 1))


def inner(c):
    """mn = c eğrisinin içerideki (m, n ≥ 2) kafes noktaları."""
    return [(m, c // m) for m in range(2, c // 2 + 1) if c % m == 0]


fig = plt.figure(figsize=(16, 6.6), facecolor="white")

# A: yükselti haritası
ax = fig.add_subplot(1, 3, 1)
ax.set_xscale("log"); ax.set_yscale("log")   # log m, log n: her eğri eğimi −1 olan bir doğru
t = np.linspace(1, N, 600)
ax.fill_between(t, 1, N / t, color="#eef3f9", zorder=0)
for c in range(2, N + 1):                  # her yükseklik bir eğri
    tt = np.linspace(1, c, 300)
    ax.plot(tt, c / tt, color=PRIME if is_prime(c) else INNER, linewidth=0.9 if is_prime(c) else 0.6,
            alpha=0.75 if is_prime(c) else 0.35, zorder=1)
tt = np.linspace(1, N, 400)
ax.plot(tt, N / tt, color=INK, linewidth=1.6, zorder=2)
for m in range(1, N + 1):
    for n in range(1, N + 1):
        c = m * n
        if c > N:
            ax.plot(m, n, "o", color=OVER, markersize=2.2, zorder=1)
        elif m == 1 or n == 1:
            ax.plot(m, n, "o", color=PRIME if is_prime(c) else EDGE, markersize=5.5, markeredgecolor="white", markeredgewidth=0.5, zorder=4)
        else:
            ax.plot(m, n, "o", color=INNER, markersize=5.5, markeredgecolor="white", markeredgewidth=0.5, zorder=4)
for c in (12, 13):                         # iki komşu yükseklik: biri bileşik, biri asal
    tt = np.linspace(1, c, 300)
    ax.plot(tt, c / tt, color=PRIME if is_prime(c) else INNER, linewidth=2.0, zorder=3)
ax.annotate("mn = 12: içeride 4 nokta", xy=(3.46, 3.46), xytext=(7.5, 11.5), fontsize=8.5, color=INNER,
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.6))
ax.annotate("mn = 13: içeride nokta yok", xy=(2.2, 13 / 2.2), xytext=(4.6, 21), fontsize=8.5, color=PRIME,
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.6))
ax.text(8.6, 4.3, f"mn = {N}", fontsize=9, color=INK, rotation=-45)
ax.set_xlim(0.86, N * 1.12); ax.set_ylim(0.86, N * 1.12); ax.set_aspect("equal")
ticks = [1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 23, 30]
ax.set_xticks(ticks); ax.set_yticks(ticks); ax.minorticks_off()
ax.set_xticklabels(ticks); ax.set_yticklabels(ticks)
ax.set_xlabel("m  (logaritmik)", color=INK); ax.set_ylabel("n  (logaritmik)", color=INK)
ax.tick_params(colors=MUTED, labelsize=8)
for s in ax.spines.values():
    s.set_color("#c9d1d9")
ax.set_title(f"A.  Yükselti haritası: mn = c, c ≤ {N}", fontsize=11, color=INK)
ax.text(0.5, -0.13, "kırmızı doğru: c asal, yalnız iki kenara değer  ·  mavi doğru: c bileşik, içeriden geçer\n"
        "kırmızı nokta: kenardaki asal  ·  mavi nokta: içerideki hücre (hep bileşik)  ·  gri: kenardaki bileşik ve 1",
        transform=ax.transAxes, fontsize=8.2, color=INK, ha="center", va="top")

# B: z = N kesiti
ax = fig.add_subplot(1, 3, 2, projection="3d")
W = 0.7
for m, n in sorted(((m, n) for m in range(1, K + 1) for n in range(1, K + 1)), key=lambda c: -(c[0] + c[1])):
    c = m * n
    if c > N:
        ax.bar3d(m - W / 2, n - W / 2, 0, W, W, c, color=OVER, alpha=0.10, edgecolor="#b8c2cc", linewidth=0.3, shade=False)
    else:
        col = INNER if (m > 1 and n > 1) else (PRIME if is_prime(c) else EDGE)
        ax.bar3d(m - W / 2, n - W / 2, 0, W, W, c, color=col, edgecolor="white", linewidth=0.4, shade=True)
xx, yy = np.meshgrid([0.5, K + 0.5], [0.5, K + 0.5])
ax.plot_surface(xx, yy, np.full_like(xx, float(N)), color=INK, alpha=0.08, linewidth=0)
ax.set_title(f"B.  z = {N} düzlemi: altında kalan sütunlar", fontsize=11, color=INK, pad=2)
ax.set_xlabel("m", color=INK, labelpad=-4); ax.set_ylabel("n", color=INK, labelpad=-4)
ax.set_xticks(range(1, K + 1)); ax.set_yticks(range(1, K + 1)); ax.set_zlim(0, K * K)
ax.tick_params(colors=MUTED, labelsize=8, pad=-2)
for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
    axis.pane.set_facecolor("white"); axis.pane.set_edgecolor("#d8dde3")
    axis._axinfo["grid"]["color"] = GRID
ax.view_init(elev=24, azim=-128)
ax.text2D(0.5, -0.09, f"dolu: mn ≤ {N}  ·  saydam: mn > {N}\nkırmızı sütunlar kenarda (m = 1 ya da n = 1) ve boyları asal",
          transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="bottom")

# C: yükseklik eksenine izdüşüm
ax = fig.add_subplot(1, 3, 3)
cs = np.arange(1, N + 1)
hits = np.array([len(inner(c)) for c in cs])
ax.bar(cs[hits > 0], hits[hits > 0], color=INNER, width=0.72)
pr = [c for c in cs if is_prime(c)]
ax.plot(pr, [0] * len(pr), "o", color=PRIME, markersize=7, markeredgecolor="white", markeredgewidth=0.6, clip_on=False, zorder=5)
ax.plot([1], [0], "o", color=EDGE, markersize=7, markeredgecolor="white", markeredgewidth=0.6, clip_on=False, zorder=5)
ax.set_xlim(0, N + 1); ax.set_ylim(0, hits.max() + 1.2)
ax.set_xticks(cs)
ax.tick_params(axis="x", colors=MUTED, labelsize=6.5, pad=7); ax.tick_params(axis="y", colors=MUTED, labelsize=8)
for lab, c in zip(ax.get_xticklabels(), cs):
    if is_prime(c):
        lab.set_color(PRIME); lab.set_fontweight("bold")
ax.set_xlabel("yükseklik c", color=INK); ax.set_ylabel("eğrinin içeride geçtiği kafes noktası: d(c) − 2", color=INK)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color("#c9d1d9")
ax.set_title("C.  İçerideki sütunların yükseklik eksenine izdüşümü", fontsize=11, color=INK)
ax.text(0.03, 0.97, f"hiçbir iç sütunun ulaşmadığı yükseklikler\n(kırmızı): {N}'a kadarki asallar, {len(pr)} tane",
        transform=ax.transAxes, fontsize=8.5, color=INK, va="top")

fig.subplots_adjust(left=0.04, right=0.985, top=0.93, bottom=0.17, wspace=0.14)
out = OUT / "sekil-asal-kontur-tr.png"
fig.savefig(out, dpi=150, facecolor="white")
print(out.name)
