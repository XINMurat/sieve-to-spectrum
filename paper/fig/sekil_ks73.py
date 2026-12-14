"""KS-73'ün sonucu: pozitiflik bir asalın yerini ne kadar sıkı tutuyor (audit/ks73-results).

Üç panel:
  A  kaydırma büyüdükçe formun en küçük özdeğeri: dört asal, logaritmik eksenler, hata payı çizgisiyle.
  B  aynı veri birinci mertebe tahmine bölünmüş: yasa w·Ω·Δu, sabit 1'e yakın, en sonda bükülüyor.
  C  tam sayı adımları: p → p + 1 ve p → p + 2'nin bedeli, hata payının kaç katı.

Sayılar sonuç dosyasından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks73.py   ->   paper/fig/sekil-ks73-tr.png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
COLORS = {101: "#d1495b", 1009: "#e0a458", 10007: "#5b84b1", 100003: "#7fb685"}

res = json.loads((ROOT / "audit/ks73-results/results.json").read_text(encoding="utf-8"))
TAU, EDGE = res["tau"], res["pi_over_omega"]
rows = res["rows"]
primes = sorted({r["p"] for r in rows})
grid = lambda p: sorted([r for r in rows if r["p"] == p and not r["move"].startswith("+")], key=lambda r: r["du"])
step = lambda p, m: next(r for r in rows if r["p"] == p and r["move"] == m)
name = lambda p: f"{p:,}".replace(",", " ")


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17, 6.3), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.1, 1.1, 0.85])

# A: özdeğer, kaydırmaya karşı
ax = fig.add_subplot(gs[0])
ax.axhspan(1e-8, TAU, color="#f0f2f5", zorder=0)
ax.axhline(TAU, color=MUTED, linewidth=0.9, linestyle="--", zorder=1)
ax.axvline(EDGE, color=MUTED, linewidth=0.8, linestyle=":", zorder=1)
for p in primes:
    g = grid(p)
    ax.plot([r["du"] for r in g], [-r["lam_min"] for r in g], "o-", color=COLORS[p], markersize=5.5, linewidth=1.3, markeredgecolor="white",
            markeredgewidth=0.6, label=f"p = {name(p)}", zorder=3)
    ax.plot([EDGE * 3.2], [2 * g[0]["w"]], "_", color=COLORS[p], markersize=12, markeredgewidth=1.8, zorder=3)
ax.text(1.3e-6, TAU * 0.55, "hata payı: 10⁻⁶ (altı okunmaz)", fontsize=8.5, color=MUTED, va="top")
ax.text(EDGE * 0.9, 2.2e-7, "π/Ω", fontsize=8.5, color=MUTED, ha="right")
ax.text(EDGE * 3.2, 2.9, "2w", fontsize=8.5, color=MUTED, ha="center")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(6e-7, 0.5); ax.set_ylim(1e-7, 6)
ax.set_xlabel("kaydırma Δu (logaritmada)", color=INK); ax.set_ylabel("formun negatife düşüşü, −λ_min", color=INK)
ax.legend(frameon=False, fontsize=9, loc="upper left")
frame(ax)
ax.set_title("A.  Kaydırdıkça pozitiflik bozuluyor: beş basamak tek doğru", fontsize=12, color=INK)
ax.text(0.5, -0.16, "eğim dört asalda da 1,00  ·  en küçük kaydırmada bile hata payının üstünde\nsağdaki kısa çizgiler: silmenin iki katı (bir boşluk, bir sahte asal); 101 onu aşıyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: birinci mertebeye oran
ax = fig.add_subplot(gs[1])
ax.axhline(1, color=INK, linewidth=0.7, zorder=1)
ax.axvline(EDGE, color=MUTED, linewidth=0.8, linestyle=":", zorder=1)
for p in primes:
    g = grid(p)
    ax.plot([r["du"] for r in g], [r["ratio_first_order"] for r in g], "o-", color=COLORS[p], markersize=5.5, linewidth=1.3,
            markeredgecolor="white", markeredgewidth=0.6, zorder=3)
    ax.text(7.5e-7, g[0]["ratio_first_order"], name(p), fontsize=8.5, color=COLORS[p], ha="right", va="center")
ax.text(EDGE * 0.9, 0.06, "π/Ω", fontsize=8.5, color=MUTED, ha="right")
ax.set_xscale("log"); ax.set_xlim(1.2e-7, 0.5); ax.set_ylim(0, 1.6)
ax.set_xlabel("kaydırma Δu (logaritmada)", color=INK); ax.set_ylabel("−λ_min / (w·Ω·Δu)", color=INK)
frame(ax)
ax.set_title("B.  Yasa: w·Ω·Δu, sabit 1 dolayında", fontsize=12, color=INK)
ax.text(0.5, -0.16, "w = log p / √p (asalın ağırlığı), Ω = 40 (bant)  ·  10⁻⁶'dan 10⁻²'ye oran değişmiyor\nπ/Ω'yı geçince yarıya iniyor: yasa doyuyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: tam sayı adımları
ax = fig.add_subplot(gs[2])
wd = 0.36
for i, p in enumerate(primes):
    for j, (m, alpha) in enumerate((("+1", 0.55), ("+2", 1.0))):
        v = -step(p, m)["lam_min"] / TAU
        x = i + (j - 0.5) * wd
        ax.bar([x], [v], width=wd, color=COLORS[p], alpha=alpha, edgecolor="white")
        ax.text(x, v * 1.25, f"{v:,.0f}".replace(",", " "), ha="center", fontsize=8, color=INK, rotation=90 if v > 9999 else 0)
ax.axhline(1, color=MUTED, linewidth=0.9, linestyle="--")
ax.text(-0.55, 1.25, "hata payı", fontsize=8.5, color=MUTED, ha="left")
ax.set_yscale("log"); ax.set_ylim(0.5, 6e6); ax.set_xlim(-0.6, len(primes) - 0.4)
ax.set_xticks(range(len(primes))); ax.set_xticklabels([name(p) for p in primes], fontsize=9, color=INK)
ax.set_ylabel("bedel, hata payının katı (logaritmik)", color=INK)
frame(ax)
ax.set_title("C.  Bir ve iki birim oynatmanın bedeli", fontsize=12, color=INK)
ax.text(0.5, -0.16, "soluk: p → p + 1  ·  koyu: p → p + 2\nasal büyüdükçe bedel düşüyor,\nama 10⁵'te bile hata payının 12 katı",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.055, right=0.985, top=0.93, bottom=0.2, wspace=0.26)
out = OUT / "sekil-ks73-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
