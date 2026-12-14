"""Çarpım ile toplam arasındaki fark: mn − (m + n) + 1 = (m − 1)(n − 1)   (audit/kiyas-2026-12-14-toplam-yigini.md, Y5).

İki panel:
  A  3 × 5 dikdörtgeni: bir satır ve bir sütun (toplam) kenarı, geri kalan (m − 1)(n − 1) içi oluşturur.
     Satır ile sütun tek bir karede çakışır: özdeşlikteki 1 o köşedir.
  B  çarpım tablosu: köşegen boyunca bir adım, değeri m + n − 1 kadar artırır. Aynı ters köşegendeki
     (m + n sabit) bütün hücreler aynı adımı atar. Renk: çarpım toplamdan küçük, eşit ya da büyük.

Çalıştırma: python paper/fig/sekil_carpim_toplam_kose.py   ->   paper/fig/sekil-carpim-toplam-kose-tr.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve().parent
M, N = 3, 5                                # A panelindeki örnek
K = 7                                      # B panelindeki tablo kenarı
INK, MUTED = "#1f2933", "#6b7785"
INNER, ROW, COL, CORNER = "#5b84b1", "#e0a458", "#7fb685", "#d1495b"
LESS, EQUAL, MORE = "#f3d9dc", "#fbe9c6", "#e8eef6"

fig = plt.figure(figsize=(14.5, 6.4), facecolor="white")

# A: dikdörtgen = iç + kenar − köşe
ax = fig.add_subplot(1, 2, 1)
for i in range(N):                         # i: sütun (n yönü), j: satır (m yönü)
    for j in range(M):
        top, left = j == M - 1, i == 0
        col = CORNER if top and left else ROW if top else COL if left else INNER
        ax.add_patch(Rectangle((i, j), 1, 1, facecolor=col, edgecolor="white", linewidth=2))
ax.plot([0, N], [M + 0.18, M + 0.18], color=ROW, linewidth=2.5)
ax.text(N / 2, M + 0.32, f"bir satır: n = {N} kare (köşe dahil)", color=INK, fontsize=10, ha="center", va="bottom")
ax.plot([-0.18, -0.18], [0, M], color=COL, linewidth=2.5)
ax.text(-0.34, M / 2, f"bir sütun: m = {M} kare (köşe dahil)", color=INK, fontsize=10, ha="right", va="center", rotation=90)
ax.text(N / 2 + 0.5, (M - 1) / 2, f"iç: (m − 1)(n − 1) = {(M - 1) * (N - 1)}", color="white", fontsize=11, ha="center", va="center",
        bbox=dict(facecolor=INNER, edgecolor="none", pad=3))
ax.annotate("köşe: satır ile sütunun\nortak karesi, iki kez sayılır", xy=(0.25, M - 0.25), xytext=(-2.7, M + 1.1), fontsize=9, color=CORNER,
            arrowprops=dict(arrowstyle="-", color=CORNER, linewidth=0.8), ha="left")
ax.text(N / 2, -0.75, f"alan = iç + satır + sütun − köşe\n{M}·{N} = {(M - 1) * (N - 1)} + {N} + {M} − 1", fontsize=11, color=INK, ha="center", va="top")
ax.text(N / 2, -2.05, f"çarpım − toplam + 1 = iç:   {M * N} − {M + N} + 1 = {(M - 1) * (N - 1)}", fontsize=11, color=INK, ha="center", va="top",
        fontweight="bold")
ax.set_xlim(-2.8, N + 0.6); ax.set_ylim(-3.0, M + 2.0); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("A.  Çarpım alan, toplam kenar, 1 de köşe", fontsize=12, color=INK)

# B: tabloda köşegen adımı
ax = fig.add_subplot(1, 2, 2)
for m in range(1, K + 1):
    for n in range(1, K + 1):
        p, s = m * n, m + n
        ax.add_patch(Rectangle((n - 0.5, m - 0.5), 1, 1, facecolor=LESS if p < s else EQUAL if p == s else MORE, edgecolor="white", linewidth=1.5))
        ax.text(n, m + 0.12, str(p), fontsize=11, color=INK, ha="center", va="center")
        ax.text(n, m - 0.27, f"{m}+{n}={s}", fontsize=6.3, color=MUTED, ha="center", va="center")
for m, n in ((2, 6), (3, 5), (4, 4), (5, 3), (6, 2)):          # m + n = 8 ters köşegeni: hepsinde adım 7
    ax.add_patch(Rectangle((n - 0.5, m - 0.5), 1, 1, facecolor="none", edgecolor=ROW, linewidth=2.2, zorder=3))
    ax.add_patch(FancyArrowPatch((n - 0.72, m - 0.72), (n - 0.30, m - 0.30), arrowstyle="-|>", mutation_scale=9, color=CORNER, linewidth=1.3, zorder=4))
    ax.text(n - 0.63, m - 0.80, "+7", fontsize=8, color=CORNER, ha="left", va="center", zorder=5)
ax.set_xlim(0.5, K + 0.5); ax.set_ylim(0.5, K + 0.5); ax.set_aspect("equal")
ax.set_xticks(range(1, K + 1)); ax.set_yticks(range(1, K + 1))
ax.set_xlabel("n", color=INK); ax.set_ylabel("m", color=INK)
ax.tick_params(colors=MUTED, labelsize=9, length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("B.  Tabloda köşegen adımı: (m − 1, n − 1) → (m, n) farkı m + n − 1", fontsize=12, color=INK)
ax.text(0.5, -0.12, "sarı çerçeve: m + n = 8 olan hücreler; hepsine köşegenden gelen adım +7 (örnek: 8 → 15, yani 2·4 → 3·5)\n"
        "pembe: çarpım < toplam (yalnız iki kenar)  ·  sarı zemin: eşit (yalnız 2·2)  ·  mavi: çarpım > toplam",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.16, wspace=0.08)
out = OUT / "sekil-carpim-toplam-kose-tr.png"
fig.savefig(out, dpi=150, facecolor="white")
print(out.name)
