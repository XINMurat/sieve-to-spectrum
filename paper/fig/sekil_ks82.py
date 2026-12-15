"""KS-82'nin sonucu: bütün asallar birlikte gerilince form (audit/ks82-results; KS-73 ve KS-78 ile karşılaştırma).

Üç panel:
  A  formun bozulması gerilmeye karşı: germe, sıkıştırma, yalnız öteleme.
  B  duyarlılık sabiti C pencereye karşı, e^(L/2) ile.
  C  formun fark ettiği en küçük hareket: tek asal (KS-73), hepsi birlikte (KS-82), dengelenmiş küme (KS-78).

Sayılar sonuç dosyalarından okunur; form yeniden hesaplanmaz. C panelindeki eşikler, saklanan
özdeğerlerden tek bölmeyle çıkar: eşik = 10^-6 / (-λ / hareket), en küçük saklanan harekette.
Çalıştırma: python paper/fig/sekil_ks82.py   ->   paper/fig/sekil-ks82-tr.png
"""
import json
from math import exp
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C_UP, C_DN, C_TR, C_REF, C_FREE = "#d1495b", "#5b84b1", "#7fb685", "#e0a458", "#3a8f5c"
TAU = 1e-6
load = lambda k: json.loads((ROOT / f"audit/ks{k}-results/results.json").read_text(encoding="utf-8"))
res, k73, k78 = load(82), load(73), load(78)
A = {r["eta"]: r for r in res["A"]}
tr = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17.5, 6.4), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 0.9, 1.05])

# A
ax = fig.add_subplot(gs[0])
xs = [10.0 ** e for e in range(-8, 0)]
c_full = -A[1e-8]["lam_min"] / 1e-8
thr = TAU / c_full
ax.plot([thr, xs[0]], [TAU, -A[xs[0]]["lam_min"]], color=C_UP, linewidth=1.0, linestyle=":")
ax.plot(xs, [-A[x]["lam_min"] for x in xs], "o-", color=C_UP, markersize=5.5, linewidth=1.4, markeredgecolor="white", markeredgewidth=0.6,
        label="germe (+η)")
ax.plot(xs, [-A[-x]["lam_min"] for x in xs], "s--", color=C_DN, markersize=4.5, linewidth=1.0, markeredgecolor="white", markeredgewidth=0.6,
        label="sıkıştırma (−η)")
ax.plot(xs, [-A[x]["lam_min_pure_translation"] for x in xs], "^-", color=C_TR, markersize=5, linewidth=1.1, markeredgecolor="white",
        markeredgewidth=0.6, label="yalnız öteleme (ağırlıklar sabit)")
ax.axhline(TAU, color=MUTED, linewidth=0.9, linestyle="--")
ax.text(0.08, TAU * 1.5, "aletin toleransı: 10⁻⁶", fontsize=8.5, color=MUTED, ha="right")
ax.plot([thr], [TAU], "o", color="white", markeredgecolor=C_UP, markersize=7, markeredgewidth=1.3)
ax.annotate(f"uzatılan doğru toleransı\nη ≈ 1,2·10⁻⁹'da kesiyor", xy=(thr, TAU), xytext=(2e-8, 3e-8), fontsize=8.8, color=C_UP,
            arrowprops=dict(arrowstyle="-", color=C_UP, linewidth=0.8))
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(4e-10, 0.2); ax.set_ylim(1e-8, 400)
ax.set_xlabel("gerilme |η|  (her asal p yerine p·(1+η))", color=INK); ax.set_ylabel("formun bozulması, −λ", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="upper left")
frame(ax)
ax.set_title("A.  Yedi basamak boyunca doğrusal", fontsize=12, color=INK)
ax.text(0.5, -0.15, f"−λ = C·|η|, C 794 ile 863 arasında (eğim {tr(res['slope_plus'], 3)}); iki yön % 5 içinde aynı\nağırlıkları da değiştirmek tepkiyi 1,85 katına çıkarıyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B
ax = fig.add_subplot(gs[1])
W = res["windows"]
cu = [next(r["C"] for r in res["B"] if r["L"] == L and r["eta"] == 1e-5) for L in W]
cd = [next(r["C"] for r in res["B"] if r["L"] == L and r["eta"] == -1e-5) for L in W]
ll = np.linspace(9.5, 14.2, 20)
ax.plot(ll, cu[-1] * np.exp((ll - W[-1]) / 2), color=C_REF, linewidth=1.4, label="e^(L/2) eğimi (son noktadan)")
ax.plot(W, cu, "o-", color=C_UP, markersize=6, linewidth=1.4, markeredgecolor="white", markeredgewidth=0.6, label="germe")
ax.plot(W, cd, "s--", color=C_DN, markersize=5, linewidth=1.0, markeredgecolor="white", markeredgewidth=0.6, label="sıkıştırma")
for L, c in zip(W, cu):
    ax.text(L + 0.22, c * 0.84, f"{c:.0f}", fontsize=8.8, color=INK, ha="left")
ax.set_yscale("log"); ax.set_xlim(5, 15.2); ax.set_ylim(40, 1600)
ax.set_xlabel("pencere L  (10⁶ için 13,8)", color=INK); ax.set_ylabel("duyarlılık sabiti C = −λ/|η|", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="upper left")
frame(ax)
ax.set_title("B.  Pencereyle büyüme: iki rejim", fontsize=12, color=INK)
ax.text(0.5, -0.15, "L = 6–10: yavaş (84 → 133)  ·  L > 10: e^(L/2)'ye yakın\nbeş noktadan tek eğim (0,29) ikisini de tarif etmiyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C
ax = fig.add_subplot(gs[2])
items = []
for p in (101, 1009, 10007, 100003):
    r = next(x for x in k73["rows"] if x["p"] == p and x["move"] == "1e-06")
    items.append((f"tek asal: {p:,}".replace(",", " "), TAU / (-r["lam_min"] / r["du"]), C_DN, False))
items.insert(0, ("bütün asallar, aynı miktarda (KS-82)", thr, C_UP, False))
kfree = max(r["max_abs_delta"] for r in k78["K"] if r["converged"])
items.append(("1 061 asal, dengelenmiş (KS-78)", kfree, C_FREE, True))
for i, (name, v, col, lower) in enumerate(items):
    y = len(items) - 1 - i
    ax.plot([v], [y], "o", color=col, markersize=8, markeredgecolor="white", zorder=3)
    if lower:
        ax.annotate("", xy=(v * 6, y), xytext=(v, y), arrowprops=dict(arrowstyle="->", color=col, linewidth=1.5))
    ax.text(v * (0.55 if not lower else 0.55), y, name, fontsize=9.2, color=INK, ha="right", va="center")
ax.set_xscale("log"); ax.set_xlim(1e-13, 1); ax.set_ylim(-0.7, len(items) - 0.3)
ax.set_yticks([])
ax.set_xlabel("formun fark ettiği en küçük hareket (logaritmada)", color=INK)
frame(ax); ax.spines["left"].set_visible(False)
ax.set_title("C.  Aynı alet, üç tür hareket", fontsize=12, color=INK)
ax.text(0.5, -0.15, "kırmızı ve mavi: bu hareketten sonra form toleransı aşıyor (KS-73: tek asal)\nyeşil: 0,03'e kadar hiç fark edilmedi; ok, eşiğin daha sağda olduğunu gösterir",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.05, right=0.985, top=0.93, bottom=0.2, wspace=0.2)
out = OUT / "sekil-ks82-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name, thr, [v for _, v, _, _ in items])
