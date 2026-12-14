"""Çarpım tablosu, toplamalardan kurulmuş bir yığın olarak (audit/kiyas-2026-12-14-toplam-yigini.md).

Üç panel:
  A  (m, n) hücresinin üstünde m tane n: her kat bir toplama. Köşegen (m = n) ayrı renkte.
  B  aynı sütun, kare + fazlalık olarak: mn = k² + k·|m − n|, k = min(m, n). Köşegende fazlalık yok.
  C  sütun tepelerinin üzerinde durduğu yüzey z = xy: satırlar ve sütunlar düz ışınlar, lifler kontur çizgileri.

Çalıştırma: python paper/fig/sekil_toplam_yigini.py   ->   paper/fig/sekil-toplam-yigini-tr.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
N = 6
W = 0.72                                   # sütun genişliği
INK, MUTED = "#1f2933", "#6b7785"
LAYER = ("#9db7d5", "#c9d8ea")             # ardışık katlar
DIAG = ("#e0a458", "#f0cc9a")              # köşegen sütunları
SQUARE, EXCESS = "#5b84b1", "#e07b54"


def style(ax, title):
    ax.set_title(title, fontsize=11, color=INK, pad=2)
    ax.set_xlabel("m", color=INK, labelpad=-4)
    ax.set_ylabel("n", color=INK, labelpad=-4)
    ax.text2D(0.02, 0.78, "yükseklik = m · n", transform=ax.transAxes, fontsize=8.5, color=MUTED)
    ax.set_xticks(range(1, N + 1)); ax.set_yticks(range(1, N + 1))
    ax.set_zlim(0, N * N)
    ax.tick_params(colors=MUTED, labelsize=8, pad=-2)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor("white"); axis.pane.set_edgecolor("#d8dde3")
        axis._axinfo["grid"]["color"] = "#e6e9ed"
    ax.view_init(elev=24, azim=-128)


def cells():
    """Arkadan öne: çizim sırası derinlik hatasını azaltır."""
    return sorted(((m, n) for m in range(1, N + 1) for n in range(1, N + 1)), key=lambda c: -(c[0] + c[1]))


fig = plt.figure(figsize=(15.5, 5.9), facecolor="white")

# A: m tane n
ax = fig.add_subplot(1, 3, 1, projection="3d")
for m, n in cells():
    pal = DIAG if m == n else LAYER
    for k in range(m):                     # m kat, her biri n yüksekliğinde
        ax.bar3d(m - W / 2, n - W / 2, k * n, W, W, n, color=pal[k % 2], edgecolor="white", linewidth=0.4, shade=True)
style(ax, "A.  Her sütun m tane n: katlar toplamalar")
ax.text2D(0.5, -0.05, "her kat bir toplama\nsarı sütunlar köşegen (m = n)", transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="bottom")

# B: kare + fazlalık
ax = fig.add_subplot(1, 3, 2, projection="3d")
for m, n in cells():
    k = min(m, n)
    ax.bar3d(m - W / 2, n - W / 2, 0, W, W, k * k, color=SQUARE, edgecolor="white", linewidth=0.4, shade=True)
    if m != n:
        ax.bar3d(m - W / 2, n - W / 2, k * k, W, W, k * abs(m - n), color=EXCESS, edgecolor="white", linewidth=0.4, shade=True)
style(ax, "B.  mn = k² + k·|m − n|: kare ve fazlalık")
ax.text2D(0.5, -0.05, "mavi: kısa kenarın karesi  ·  turuncu: fark kadar fazlalık\nköşegende yalnız mavi", transform=ax.transAxes,
          fontsize=8.5, color=INK, ha="center", va="bottom")

# C: yüzey ve ışınlar
ax = fig.add_subplot(1, 3, 3, projection="3d")
x = np.linspace(0, N, 60)
X, Y = np.meshgrid(x, x)
ax.plot_surface(X, Y, X * Y, color="#dfe7f1", alpha=0.55, linewidth=0, antialiased=True, shade=False)
for m in range(1, N + 1):                  # iki cetvel ailesi: sabit m ve sabit n doğruları
    ax.plot([m, m], [0, N], [0, m * N], color=SQUARE, linewidth=1.1)
    ax.plot([0, N], [m, m], [0, m * N], color=MUTED, linewidth=0.7)
t = np.linspace(12 / N, N, 200)            # mn = 12 lifi: bir kontur
ax.plot(t, 12 / t, 12, color=EXCESS, linewidth=2.2)
for m in range(1, N + 1):
    if 12 % m == 0 and 12 // m <= N:
        ax.scatter([m], [12 // m], [12], color=EXCESS, s=34, depthshade=False, edgecolor="white", linewidth=0.6)
d = np.arange(0, N + 1)
ax.plot(d, d, d * d, color=DIAG[0], linewidth=2.2)   # köşegen: kareler
ax.scatter(d[1:], d[1:], d[1:] ** 2, color=DIAG[0], s=26, depthshade=False, edgecolor="white", linewidth=0.6)
style(ax, "C.  Tepelerin yüzeyi z = xy: satırlar düz ışınlar")
ax.set_xlim(0, N); ax.set_ylim(0, N)
ax.text2D(0.5, -0.05, "mavi doğrular: sabit m (eğimi m olan ışın)  ·  sarı: köşegen, kareler\nturuncu: mn = 12 lifi, noktalar 12'nin bölenleri",
          transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="bottom")

fig.subplots_adjust(left=0.01, right=0.99, top=0.95, bottom=0.11, wspace=0.02)
out = OUT / "sekil-toplam-yigini-tr.png"
fig.savefig(out, dpi=150, facecolor="white")
print(out.name)
