"""KS-75'in sonucu: blok sınırına neden tam ulaşılıyor (audit/ks75-results).

Üç panel:
  A  şema: pencerede bloklardan artan serbest aralık ℓ; uzun ve kısa iki örnek.
  B  sınıra uzaklık ℓ'ye karşı: gerçek form varken ve yokken, iki ve üç blok.
  C  en küçük özdeğerin kaç katlı olduğu, önceden yazılan 12,7·ℓ − 19 doğrusuyla.

Sayılar sonuç dosyasından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks75.py   ->   paper/fig/sekil-ks75-tr.png
"""
import json
from math import pi
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C3, C2, C_FREE, C_LINE = "#d1495b", "#5b84b1", "#7fb685", "#e0a458"
FLOOR = 1e-13

res = json.loads((ROOT / "audit/ks75-results/results.json").read_text(encoding="utf-8"))
L, OMEGA, rows = res["L"], res["omega"], res["rows"]
arm = lambda a: sorted([r for r in rows if r["arm"] == a], key=lambda r: r["ell"])
clip = lambda v: max(abs(v), FLOOR)


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17, 6.3), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.15, 0.9])

# A: şema
ax = fig.add_subplot(gs[0])
for y, ell, lab in ((1.6, 4.0, "ℓ = 4: sınıra tam ulaşılıyor"), (0.0, 0.4, "ℓ = 0,4: sınır kaçırılıyor")):
    u = (L - ell) / 2
    ax.add_patch(Rectangle((0, y - 0.09), L, 0.18, color="#e3e7ec", zorder=1))
    for k in range(3):
        ax.add_patch(Rectangle((k * u, y - 0.09), ell, 0.18, color=C_FREE, zorder=2))
    for k in range(2):
        ax.annotate("", xy=((k + 1) * u, y + 0.33), xytext=(k * u, y + 0.33), arrowprops=dict(arrowstyle="<->", color=C_LINE, linewidth=1.2))
        ax.text((k + 0.5) * u, y + 0.42, "u", ha="center", fontsize=9, color=C_LINE)
    ax.text(L / 2, y - 0.38, lab, ha="center", fontsize=9.5, color=INK)
ax.text(L / 2, 2.45, "pencere: log 10⁶ = 13,8  ·  üç blok", ha="center", fontsize=8.5, color=MUTED)
ax.set_xlim(-0.8, L + 0.8); ax.set_ylim(-0.75, 2.7); ax.axis("off")
ax.set_title("A.  Serbest aralık: bloklardan artan pay", fontsize=12, color=INK)
ax.text(0.5, -0.04, "yeşil: sınıra ulaşan fonksiyonun yaşadığı yer (her blokta ℓ uzunluğunda)\nalet oraya yaklaşık 12,7·ℓ fonksiyon sığdırıyor; gerçek form 19 yön kaplıyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: sınıra uzaklık
ax = fig.add_subplot(gs[1])
ax.axhspan(FLOOR / 3, 1e-11, color="#f0f2f5", zorder=0)
ax.axhline(1e-6, color=MUTED, linewidth=0.9, linestyle="--", zorder=1)
for a, col, name in (("S3", C3, "üç blok"), ("S2", C2, "iki blok")):
    rs = arm(a)
    ax.plot([r["ell"] for r in rs], [clip(1 - r["r"]) for r in rs], "o-", color=col, markersize=5.5, linewidth=1.4, markeredgecolor="white",
            markeredgewidth=0.6, label=f"{name}, gerçek form var", zorder=3)
    ax.plot([r["ell"] for r in rs], [clip(1 - r["r0"]) for r in rs], "o--", color=col, markersize=4, linewidth=1.0, alpha=0.55,
            markerfacecolor="white", label=f"{name}, form yok", zorder=2)
ax.text(3.95, 1.6e-6, "\"ulaşıldı\" eşiği: 10⁻⁶", fontsize=8.5, color=MUTED, ha="right", va="bottom")

ax.text(3.95, 2.2e-13, "hesabın tabanı (ölçülemez)", fontsize=8.5, color=MUTED, ha="right", va="center")
ax.axvspan(1.0, 1.2, color=C_LINE, alpha=0.18, zorder=0)
ax.text(1.1, 3, "geçiş", fontsize=8.5, color=INK, ha="center")
ax.set_yscale("log"); ax.set_ylim(FLOOR / 3, 12); ax.set_xlim(0, 4.1)
ax.set_xlabel("serbest aralık ℓ", color=INK); ax.set_ylabel("sınıra uzaklık, 1 − bedel/sınır", color=INK)
ax.legend(frameon=False, fontsize=8.6, loc="upper right")
frame(ax)
ax.set_title("B.  Sınıra uzaklık: ℓ ≈ 1'de kapanıyor", fontsize=12, color=INK)
ax.text(0.5, -0.16, "kesikli: yalnız kütle (alet sınıra ℓ = 0,4'te ulaşabiliyor)\ndüz: gerçek formla (1,0 – 1,2'de); aradaki fark formun kapladığı yönlerin bedeli",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: kat sayısı
ax = fig.add_subplot(gs[2])
xx = np.linspace(1.5, 4.2, 50)
ax.plot(xx, OMEGA / pi * xx - 19, color=C_LINE, linewidth=1.4, label="önceden yazılan: 12,7·ℓ − 19", zorder=1)
for a, col, name, mk, dx in (("S3", C3, "üç blok", "o", -0.035), ("S2", C2, "iki blok", "s", 0.035)):
    rs = arm(a)
    ax.plot([r["ell"] + dx for r in rs], [r["d"] for r in rs], mk, color=col, markersize=6, markeredgecolor="white", markeredgewidth=0.6,
            linestyle="none", label=f"ölçülen, {name}", zorder=3)
for r in arm("S3"):
    if r["ell"] >= 2.5:
        ax.text(r["ell"] - 0.15, r["d"] + 1.2, str(r["d"]), fontsize=9, color=INK, ha="right")
ax.set_xlim(0, 4.3); ax.set_ylim(-1, 36)
ax.set_xlabel("serbest aralık ℓ", color=INK); ax.set_ylabel("en küçük özdeğerin kat sayısı d", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="upper left")
frame(ax)
ax.set_title("C.  Boş yönlerin sayısı tahmin edildiği gibi", fontsize=12, color=INK)
ax.text(0.5, -0.16, "ℓ = 2,5 / 3 / 4'te öngörü 13, 19, 32; ölçülen 14, 19, 31\n19: gerçek formun bu pencerede kapladığı yön sayısı (KS-56)",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.02, right=0.985, top=0.93, bottom=0.2, wspace=0.22)
out = OUT / "sekil-ks75-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
