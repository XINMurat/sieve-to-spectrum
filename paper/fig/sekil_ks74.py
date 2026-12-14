"""KS-74'ün sonucu: 101'in bedeli neden ağırlığının 2,8 katı (audit/ks74-results).

Üç panel:
  A  mekanizma: pencereye bir asalın logaritması kaç kez sığıyorsa o kadar blok; şema.
  B  ölçülen bedel (ağırlığın katı) blok sayısına karşı, 2·cos(π/(m+1)) eğrisiyle.
  C  iki açıklamanın ayrıldığı yer: kuvveti olmayan 102 ile kuvvetleri yerinde duran 101.

Sayılar sonuç dosyasından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks74.py   ->   paper/fig/sekil-ks74-tr.png
"""
import json
from math import cos, log, pi
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C_F, C_D, C_M, C_LINE = "#5b84b1", "#d1495b", "#7fb685", "#e0a458"

res = json.loads((ROOT / "audit/ks74-results/results.json").read_text(encoding="utf-8"))
L, rows = res["L"], res["rows"]
arm = lambda a: [r for r in rows if r["arm"] == a]
tr = lambda v, n=4: f"{v:.{n}f}".replace(".", ",")
c = lambda m: 2 * cos(pi / (m + 1))


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17, 6.3), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.1, 0.85])

# A: şema
ax = fig.add_subplot(gs[0])
examples = [(2002, "2002"), (102, "102"), (62, "62"), (12, "12")]
for i, (x, lab) in enumerate(examples):
    y = len(examples) - 1 - i
    u = log(x); m = int(L / u + 1e-12) + 1
    ax.plot([0, L], [y, y], color="#c9d1d9", linewidth=6, solid_capstyle="butt", zorder=1)
    pts = [k * u for k in range(m)]
    ax.plot(pts, [y] * m, "o", color=C_F, markersize=11, markeredgecolor="white", markeredgewidth=1, zorder=3)
    for a, b in zip(pts[:-1], pts[1:]):
        ax.annotate("", xy=(b, y + 0.2), xytext=(a, y + 0.2), arrowprops=dict(arrowstyle="<->", color=C_LINE, linewidth=1.2))
    ax.text(-0.4, y, lab, ha="right", va="center", fontsize=10, color=INK)
    ax.text(L + 0.4, y, f"{m} blok → {tr(c(m), 3)}", ha="left", va="center", fontsize=9.5, color=INK)
ax.text(L / 2, len(examples) - 0.45, "pencere: log 10⁶ = 13,8", ha="center", fontsize=8.5, color=MUTED)
ax.set_xlim(-2.6, L + 6.2); ax.set_ylim(-0.6, len(examples) - 0.2); ax.axis("off")
ax.set_title("A.  Mekanizma: logaritma pencereye kaç kez sığıyor", fontsize=12, color=INK)
ax.text(0.5, -0.06, "noktalar: birbirinden log x uzaklıkta, pencereye sığan parçalar\nher ok bir komşuluk; parçalar birbirini güçlendirir, bedel 2·cos(π/(m+1)) olur",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: bedel, blok sayısına karşı
ax = fig.add_subplot(gs[1])
mm = np.linspace(1.6, 6.6, 200)
ax.plot(mm, 2 * np.cos(pi / (mm + 1)), color=C_LINE, linewidth=1.4, zorder=1, label="2·cos(π/(m+1))")
ax.axhline(2, color=MUTED, linewidth=0.8, linestyle=":")
ax.text(6.6, 2.02, "sınır: 2", fontsize=8.5, color=MUTED, ha="right", va="bottom")
for a, col, lab, dx, mk in (("F", C_F, "sahte kütle (kuvveti yok)", -0.09, "o"), ("D", C_D, "birinci kuvvet silindi", 0.09, "s")):
    rs = arm(a)
    ax.plot([r["m"] + dx for r in rs], [r["cost_in_w"] for r in rs], mk, color=col, markersize=7, markeredgecolor="white", markeredgewidth=0.7,
            linestyle="none", label=lab, zorder=3)
rs = arm("M")
ax.plot([r["m"] for r in rs], [r["cost_in_w"] / 2 for r in rs], "^", color=C_M, markersize=7.5, markeredgecolor="white", markeredgewidth=0.7,
        linestyle="none", label="yer değiştirmenin yarısı", zorder=4)
for m, name in ((2, "1"), (3, "√2"), (4, "altın oran"), (5, "√3"), (6, "1,802")):
    ax.text(m, c(m) - 0.085, name, ha="center", va="top", fontsize=8.5, color=MUTED)
ax.set_xticks([2, 3, 4, 5, 6]); ax.set_xlim(1.5, 6.7); ax.set_ylim(0.8, 2.12)
ax.set_xlabel("pencereye sığan blok sayısı m", color=INK); ax.set_ylabel("bedel, ağırlığın katı (−λ_min / w)", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="lower right")
frame(ax)
ax.set_title("B.  On sekiz ölçüm tek eğri üzerinde", fontsize=12, color=INK)
ax.text(0.5, -0.16, "on beş tek kütleli durum eğriye on bir basamak uyuyor\nyer değiştirme iki katın %99,4 – %99,95'i",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: iki açıklamanın ayrıldığı yer
ax = fig.add_subplot(gs[2])
f102 = next(r for r in arm("F") if r["x"] == 102); d101 = next(r for r in arm("D") if r["x"] == 101)
bars = [("\"kuvvetler\"\naçıklaması\n102 için", 1.0, "#c9d1d9"), ("\"bloklar\"\naçıklaması\n102 için", c(3), C_LINE),
        ("ölçülen\n102\n(kuvvetsiz)", f102["cost_in_w"], C_F), ("ölçülen\n101\n(kuvvetli)", d101["cost_in_w"], C_D)]
for i, (lab, v, col) in enumerate(bars):
    ax.bar([i], [v], width=0.62, color=col, edgecolor="white")
    ax.text(i, v + 0.03, tr(v), ha="center", fontsize=9.5, color=INK)
ax.set_xticks(range(len(bars))); ax.set_xticklabels([b[0] for b in bars], fontsize=8.3, color=INK)
ax.set_ylim(0, 1.75); ax.set_ylabel("bedel, ağırlığın katı", color=INK)
frame(ax)
ax.set_title("C.  Ayıran sınama: kuvveti olmayan 102", fontsize=12, color=INK)
ax.text(0.5, -0.17, "102'nin formda karesi de küpü de yok, yine √2 ödüyor:\nfazlalık kuvvetlerden değil, pencereden",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.03, right=0.985, top=0.93, bottom=0.24, wspace=0.2)
out = OUT / "sekil-ks74-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
