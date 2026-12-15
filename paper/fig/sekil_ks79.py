"""KS-79'un sonucu: adım 1'e yaklaşırken dizinin boşlukları (audit/ks79-results).

Üç panel:
  A  tam eşitlikle boşluk oranı: adım 1'den ayrılınca sıçrıyor.
  B  toleransla, tam sayılar gerilince (F2): boşluk resimleri üst üste, 300'e kadar.
  C  toleransla, başlangıç sabitken (F1): aynı düzen.

Sayılar sonuç dosyasından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks79.py   ->   paper/fig/sekil-ks79-tr.png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C1, C2, C_PRIME, C_COMP, C_LINE = "#d1495b", "#5b84b1", "#1f2933", "#e0a458", "#3a8f5c"

res = json.loads((ROOT / "audit/ks79-results/results.json").read_text(encoding="utf-8"))
E, T = res["E"], res["T"]
ETAS = [0.0, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3]
LAB = ["0", "0,00001", "0,00003", "0,0001", "0,0003", "0,001", "0,003"]
primes = set(next(r for r in T if r["family"] == "F2" and r["eps"] == 0.01 and r["eta"] == 0.0)["gap_partners_to_300"])


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(18, 6.4), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[0.75, 1.1, 1.1])

# A: tam eşitlik
ax = fig.add_subplot(gs[0])
qs = [1000, 100, 10, 5, 4, 3, 2, 1]
for fam, col, name in (("F1", C1, "başlangıç 2'de sabit (F1)"), ("F2", C2, "tam sayılar gerilmiş (F2)")):
    sh = {r["q"]: r["share"] for r in E if r["family"] == fam}
    ax.plot([1 / q for q in qs], [100 * sh[q] for q in qs], "o-", color=col, markersize=5.5, linewidth=1.4, markeredgecolor="white",
            markeredgewidth=0.6, label=name)
    p0 = 100 * sh[0]
ax.axhline(p0, color=C_LINE, linewidth=1.1, linestyle="--")
ax.text(1.0, p0 + 2.5, f"adım tam 1: % {p0:.0f} (asallar)".replace(".", ","), fontsize=8.8, color=C_LINE, ha="right")
ax.set_xscale("log"); ax.set_ylim(0, 108)
ax.set_xlabel("adımın 1'den farkı, η", color=INK); ax.set_ylabel("boşluk olan elemanların oranı (%)", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="center left", bbox_to_anchor=(0.02, 0.4))
frame(ax)
ax.set_title("A.  Tam eşitlikle: resim sıçrıyor", fontsize=12, color=INK)
ax.text(0.5, -0.15, "η ne kadar küçük olursa olsun neredeyse her şey boşluk\ntam sayılar yakın dizilerin limiti değil",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")


def strips(ax, fam, title, note):
    for i, eta in enumerate(ETAS):
        g = next(r for r in T if r["family"] == fam and r["eps"] == 0.01 and r["eta"] == eta)["gap_partners_to_300"]
        pr = [c for c in g if c in primes]; co = [c for c in g if c not in primes]
        ax.plot(co, [i] * len(co), "|", color=C_COMP, markersize=13, markeredgewidth=1.3)
        ax.plot(pr, [i] * len(pr), "|", color=C_PRIME, markersize=13, markeredgewidth=1.3)
    ax.set_yticks(range(len(ETAS))); ax.set_yticklabels(LAB, fontsize=8.8, color=INK)
    ax.set_ylim(len(ETAS) - 0.4, -0.6); ax.set_xlim(0, 302)
    ax.set_xlabel("elemanın karşılık geldiği tam sayı", color=INK); ax.set_ylabel("η", color=INK)
    frame(ax)
    ax.set_title(title, fontsize=12, color=INK)
    ax.text(0.5, -0.15, note, transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")


ax = fig.add_subplot(gs[1])
strips(ax, "F2", "B.  Toleransla, gerilmiş tam sayılar: büyükten küçüğe",
       "siyah: asal olan boşluk  ·  turuncu: boşluğa dönüşen bileşik (tolerans 0,01)\nbileşikler 0,01/η'dan itibaren boşluk: 1000 (görünmüyor), 334 (görünmüyor), 100, 34, 10")
ax = fig.add_subplot(gs[2])
strips(ax, "F1", "C.  Toleransla, başlangıç sabit: çarpanlara göre",
       "çift sayılar hiç boşluk olmuyor; ilk gidenler yakın iki asalın çarpımı\n161 = 7×23 (η = 0,0001), 77 = 7×11, 35 = 5×7, 25 = 5×5")

fig.subplots_adjust(left=0.05, right=0.985, top=0.93, bottom=0.2, wspace=0.22)
out = OUT / "sekil-ks79-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
