"""KS-77'nin sonucu: asal tarafının ne kadarı bir asalı sabitliyor (audit/ks77-results).

Üç panel:
  A  şema: pencerede tam bilinen ve düzleştirilen kısımlar, altı örnek (hedef 10 007).
  B  hedef yerindeyken en küçük özdeğer, her düzen ve iki hedef için.
  C  hedef kaydırılınca formun ne kadar kötüleştiği, dört düzen (hedef 10 007).

Sayılar sonuç dosyasından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks77.py   ->   paper/fig/sekil-ks77-tr.png
"""
import json
from math import log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
C_BAD, C_OK, C_KNOWN, C_SMOOTH, C_T = "#d1495b", "#3a8f5c", "#5b84b1", "#e3e7ec", "#e0a458"

res = json.loads((ROOT / "audit/ks77-results/results.json").read_text(encoding="utf-8"))
L, rows = res["L"], res["rows"]
get = lambda p, arm, case: next(r for r in rows if r["p"] == p and r["arm"] == arm and r["case"] == case)
tr = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")
P = 10007
UP = log(P)


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(17.5, 6.6), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.0, 0.95])

# A: şema
ax = fig.add_subplot(gs[0])
sm = log(100)
ex = [("hepsi", "F", "full", [(0, L)]),
      ("yalnız küçük asallar (≤ 100)", "S", "Y=100", [(0, sm)]),
      ("yalnız komşular (± 1)", "N", "r=1.0", [(UP - 1, UP + 1)]),
      ("küçükler + komşular (± 1)", "SN", "r=1.0", [(0, sm), (UP - 1, UP + 1)]),
      ("komşular hariç hepsi (± 0,2)", "C", "r=0.2", [(0, UP - 0.2), (UP + 0.2, L)]),
      ("son % 5 hariç hepsi", "T", "l=0.05", [(0, L - 0.05)])]
for i, (name, arm, case, R) in enumerate(ex):
    y = len(ex) - 1 - i
    r = get(P, arm, case)
    ax.add_patch(Rectangle((0, y - 0.13), L, 0.26, color=C_SMOOTH, zorder=1))
    for a, b in R:
        ax.add_patch(Rectangle((a, y - 0.13), b - a, 0.26, color=C_KNOWN, zorder=2))
    ax.plot([UP], [y], marker="v", color=INK, markersize=6, zorder=4)
    ax.text(0, y + 0.24, name, fontsize=9.3, color=INK, va="bottom")
    ok = r["located"]
    lam = "0" if r["positive"] else tr(r["lam0"], 3 if abs(r["lam0"]) < 0.05 else 2).replace("-", "−")
    ax.text(L + 0.35, y, f"λ₀ = {lam}\n" + ("yerinde" if ok else "yerinde değil"), fontsize=9, color=C_OK if ok else C_BAD, va="center")
ax.text(UP, len(ex) - 0.35, "hedef: 10 007", fontsize=8.5, color=INK, ha="center")
ax.set_xlim(-0.3, L + 4.6); ax.set_ylim(-0.6, len(ex) - 0.1); ax.axis("off")
ax.set_title("A.  Neyi tam bildik, neyi düzleştirdik", fontsize=12, color=INK)
ax.text(0.5, -0.02, "mavi: asallar tam yerinde  ·  gri: yerlerine düzgün yoğunluk kondu\nbant soldan sağa log n; pencerenin sonu 10⁶",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: en küçük özdeğer
ax = fig.add_subplot(gs[1])
order = [("S", "küçük asallar"), ("N", "komşular"), ("SN", "küçükler + komşular"), ("C", "komşular hariç"), ("T", "uç kesik")]
y, ticks, labs = 0, [], []
for arm, name in order:
    cases = [r["case"] for r in rows if r["p"] == P and r["arm"] == arm]
    y0 = y
    for k, _ in enumerate(cases):
        for p, dy, mk in ((10007, 0.16, "o"), (1009, -0.16, "s")):
            r = [x for x in rows if x["p"] == p and x["arm"] == arm][k]
            col = C_OK if r["located"] else C_BAD
            ax.plot([-r["lam0"]], [y + dy], mk, color=col, markersize=5.5, markeredgecolor="white", markeredgewidth=0.6, zorder=3)
        y += 1
    ticks.append((y0 + y - 1) / 2); labs.append(name)
    ax.axhline(y - 0.5, color="#e3e7ec", linewidth=0.8, zorder=1)
    y += 0.3
ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=9, color=INK)
ax.invert_yaxis()
ax.set_xscale("log"); ax.set_xlim(1e-3 / 2, 8)
ax.set_xlabel("form ne kadar negatif: −λ₀  (hedef yerindeyken)", color=INK)
for mk, lab, col in (("o", "hedef 10 007", MUTED), ("s", "hedef 1 009", MUTED)):
    ax.plot([], [], mk, color=col, markersize=5.5, linestyle="none", label=lab)
ax.plot([], [], "o", color=C_BAD, linestyle="none", markersize=5.5, label="hedef yerinde değil")
ax.plot([], [], "o", color=C_OK, linestyle="none", markersize=5.5, label="hedef yerinde")
ax.legend(frameon=False, fontsize=8.8, loc="center left")
frame(ax)
ax.set_title("B.  Hiçbir parça formu pozitif tutmuyor", fontsize=12, color=INK)
ax.text(0.5, -0.14, "her satır bir düzen (17 düzen, iki hedef); hepsi tam bilinince λ₀ = 0\nyalnız uç kesildiğinde hedef yerinde kalıyor (en altta: son % 5, % 18, % 50)",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: kaydırmaya tepki
ax = fig.add_subplot(gs[2])
ds = [-0.03, -0.01, -0.003, 0.0, 0.003, 0.01, 0.03]
for arm, case, col, lab in (("F", "full", INK, "hepsi biliniyor"), ("T", "l=0.05", C_OK, "son % 5 hariç"),
                            ("T", "l=0.2", C_T, "son % 18 hariç"), ("N", "r=2.0", C_BAD, "yalnız komşular (± 2)")):
    r = get(P, arm, case)
    v = [0.0 if d == 0 else r["lam0"] - r["lam_moved"][str(d)] for d in ds]
    ax.plot(ds, v, "o-", color=col, markersize=5, linewidth=1.5, markeredgecolor="white", markeredgewidth=0.6, label=lab)
ax.axhline(0, color=MUTED, linewidth=0.8, linestyle="--")
ax.text(-0.031, -0.004, "bu çizginin altı:\nkaydırmak formu iyileştiriyor", fontsize=8.5, color=MUTED, ha="left", va="top")
ax.set_xlabel("hedefin kaydırılması δ (log birimi)", color=INK)
ax.set_ylabel("formun kötüleşmesi, λ₀ − λ(δ)", color=INK)
ax.legend(frameon=False, fontsize=8.8, loc="upper center")
frame(ax)
ax.set_title("C.  Çukur mu, eğim mi", fontsize=12, color=INK)
ax.text(0.5, -0.14, "çukur (V): her iki yön de kötüleştiriyor, hedef sabit\neğim (kırmızı): bir yön iyileştiriyor, doğru yer en iyi yer değil",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.015, right=0.985, top=0.93, bottom=0.19, wspace=0.3)
out = OUT / "sekil-ks77-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
