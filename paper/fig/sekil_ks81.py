"""KS-81'in sonucu: bileşiklerin binom ölçeği (audit/ks81-results, audit/ks80-results).

Üç panel:
  A  her bileşik için binom oranı b(n); tekrarsız ve tekrarlı çarpanlılar ayrı renkte.
  B  binom oranı, KS-80'in dayanıklılığına karşı.
  C  bir asalın iki katı olan sayılarda b(n), ikilik yazılıştaki 1 sayısına karşı.

b ve dayanıklılık sonuç dosyalarından okunur, yeniden hesaplanmaz. Yalnızca sayıların sınıfı
(tekrarsız çarpanlı mı, bir asalın iki katı mı) ve ikilik yazılışı burada n'den çıkarılır.
Çalıştırma: python paper/fig/sekil_ks81.py   ->   paper/fig/sekil-ks81-tr.png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C_SF, C_REP, C_PT, C_HI = "#5b84b1", "#e0a458", "#6b7785", "#d1495b"

res = json.loads((ROOT / "audit/ks81-results/results.json").read_text(encoding="utf-8"))
k80 = {r["c"]: r["robustness"] for r in json.loads((ROOT / "audit/ks80-results/results.json").read_text(encoding="utf-8"))["table"]}
b = {int(n): v for n, v in res["b"].items()}
tr = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")


def squarefree(n):
    return all(n % (p * p) for p in range(2, int(n ** 0.5) + 1))


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17.5, 6.4), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.0, 0.95])

# A: b(n)
ax = fig.add_subplot(gs[0])
sf = [n for n in b if squarefree(n)]; rp = [n for n in b if not squarefree(n)]
ax.plot(rp, [b[n] for n in rp], ".", color=C_REP, markersize=3.2, label="bir asal çarpan tekrarlanıyor", zorder=2)
ax.plot(sf, [b[n] for n in sf], ".", color=C_SF, markersize=3.2, label="çarpanlar tekrarsız", zorder=3)
ax.axhline(1, color=INK, linewidth=0.9, linestyle="--")
ax.text(1990, 1.012, "asallar: tam 1", fontsize=8.8, color=INK, ha="right")
for n, dy in ((1022, -0.045), (1028, -0.07)):
    ax.plot([n], [b[n]], "o", color=C_HI, markersize=6, markeredgecolor="white", zorder=5)
ax.annotate("1022 = 2·7·73\n" + tr(b[1022]), xy=(1022, b[1022]), xytext=(1120, 0.47), fontsize=8.8, color=C_HI,
            arrowprops=dict(arrowstyle="-", color=C_HI, linewidth=0.8))
ax.annotate("1028 = 2²·257\n" + tr(b[1028]), xy=(1028, b[1028]), xytext=(640, 1.035), fontsize=8.8, color=C_HI,
            arrowprops=dict(arrowstyle="-", color=C_HI, linewidth=0.8))
ax.set_xlim(0, 2010); ax.set_ylim(0.3, 1.09)
ax.set_xlabel("n (bileşik sayılar)", color=INK); ax.set_ylabel("n'ye bölünen ara binom katsayılarının oranı, b(n)", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="lower right", markerscale=3)
frame(ax)
ax.set_title("A.  Binom ölçeği: asallar 1'de, bileşikler altında", fontsize=12, color=INK)
g = res["groups"]
ax.text(0.5, -0.15, f"ortanca: tekrarsız iki asal {tr(g['squarefree, 2 primes']['median'])} · kare bölüyor "
        f"{tr(g['p^2 exactly divides for some p (no cube)']['median'])} · küp bölüyor {tr(g['a cube or higher divides']['median'])}\n"
        "2'nin kuvvetlerinin hemen altında oran çöküyor (511, 1023 çevresi)",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: KS-80 ile
ax = fig.add_subplot(gs[1])
ns = [n for n in b if k80.get(n) is not None]
ax.plot([k80[n] for n in ns], [b[n] for n in ns], ".", color=C_PT, markersize=3.2, alpha=0.7)
ax.set_xscale("log"); ax.set_ylim(0.3, 1.09)
ax.set_xlabel("KS-80'in dayanıklılığı (dikdörtgenin ızgaraya oturması)", color=INK); ax.set_ylabel("b(n)", color=INK)
frame(ax)
ax.set_title("B.  İki ölçek: aynı yön, farklı sayılar", fontsize=12, color=INK)
ax.text(0.03, 0.05, f"sıra ilişkisi {tr(res['spearman_b_robustness'])}".replace("-", "−"), transform=ax.transAxes, fontsize=10, color=INK)
ax.text(0.5, -0.15, "dayanıklı sayılar (sağda) binom ölçeğinde düşük\nama ilişki tam değil: aynı dayanıklılıkta b geniş bir aralığa yayılıyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: 2p ve ikilik 1 sayısı
ax = fig.add_subplot(gs[2])
tp = [n for n in b if n % 2 == 0 and n > 4 and is_prime(n // 2)]
ones = [bin(n).count("1") for n in tp]
big = [n for n in tp if n >= 200]; sm = [n for n in tp if n < 200]
ax.plot([bin(n).count("1") for n in big], [b[n] for n in big], "o", color=C_SF, markersize=4.5, alpha=0.6, markeredgecolor="white",
        markeredgewidth=0.4, label="n ≥ 200")
ax.plot([bin(n).count("1") for n in sm], [b[n] for n in sm], "o", color="white", markersize=4.5, markeredgecolor=C_REP, markeredgewidth=1.0,
        label="n < 200")
ax.legend(frameon=False, fontsize=8.8, loc="lower left")
ax.set_xlabel("n'nin ikilik yazılışındaki 1 sayısı", color=INK); ax.set_ylabel("b(n)", color=INK)
ax.set_ylim(0.3, 1.09); ax.set_xticks(range(min(ones), max(ones) + 1))
frame(ax)
ax.set_title("C.  Bir asalın iki katı: belirleyen basamaklar", fontsize=12, color=INK)
ax.text(0.5, -0.15, f"aynı çarpan yapısı (2 × asal, {len(tp)} sayı), oran {tr(min(b[n] for n in tp))} ile {tr(max(b[n] for n in tp), 3)} arasında\n"
        "çok 1 = eldesiz toplanan çok k = 2'ye bölünmeyen çok katsayı",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.05, right=0.985, top=0.93, bottom=0.2, wspace=0.22)
out = OUT / "sekil-ks81-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
