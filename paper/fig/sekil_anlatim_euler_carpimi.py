"""Sekil 19 ve 20: Euler carpimi kaldirilinca sifirlar (KS-60, KS-61, KS-62), kayitli sonuclardan."""
import json
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "legend.fontsize": 10.5})
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
load = lambda k: json.loads((ROOT / "audit" / f"ks{k}-results" / "results.json").read_text(encoding="utf-8"))
r60, r61, r62 = load(60), load(61), load(62)
BLUE, RED, GREY, GREEN, ORANGE = "#1f5fa8", "#c0392b", "#7f8c8d", "#2e8b57", "#e67e22"

# KS-60: sag yarim duzlemdeki kokler, dilim bindirmesinden gelen tekrarlar ayiklanmis
roots = []
for sl in r60["off_line_search"]:
    for r in sl["roots"]:
        if not any(abs(r["re"] - a) < 1e-6 and abs(r["im"] - b) < 1e-6 for a, b in roots):
            roots.append((r["re"], r["im"]))
roots = np.array(roots); on60 = np.array(r60["F_zeros_on_line"])
assert len(roots) == 35 and len(on60) == 183
mid = [(s["t1"] + s["t2"]) / 2 for s in r60["slices"]]
on_s = [s["F"]["on_line"] for s in r60["slices"]]; off_s = [s["F"]["off_line"] for s in r60["slices"]]
tot = r60["totals"]

# KS-61
cs = [float(r["c"]) for r in r61["rows"]]; off61 = [r["off_line"] for r in r61["rows"]]
loops = {}
for p in r61["paths"]:
    pts = [tuple(q) for q in p["path"]]
    end = (sum(p["event"]["c_bracket"]) / 2, 0.5, p["event"]["height"])
    loops.setdefault(p["zero"], []).extend(pts + [end])
loops = {k: np.array(sorted(set(v))) for k, v in loops.items()}

# KS-62
def zeros62(a):
    row = next(r for r in r62["rows"] if abs(r["a_value"] - a) < 1e-9)
    return np.array([[float(z[0]), float(z[1])] for z in row["zeros"]])

T19 = {"tr": ("(a) x² + 5y² serisinin sıfırları, 1 ≤ Im s ≤ 200", "Im s", "Re s", "doğruda (183)", "doğrunun dışında (70)",
              "(b) Onluk dilimlerde sayım", "Im s", "sıfır sayısı", "doğruda", "dışında",
              "(c) Doğrudaki pay", ["A", "B", "A + B"], ["Euler çarpımı var", "yok"]),
       "en": ("(a) Zeros of the series of x² + 5y², 1 ≤ Im s ≤ 200", "Im s", "Re s", "on the line (183)", "off the line (70)",
              "(b) Counts in slices of ten", "Im s", "number of zeros", "on the line", "off",
              "(c) Share on the line", ["A", "B", "A + B"], ["Euler product", "none"])}
T20 = {"tr": ("(a) x² + c·y²: doğrunun dışındaki sıfır sayısı (Im s ≤ 40)", "c", "dışındaki sıfır", "tek sınıf: hepsi doğruda",
              "(b) c = 5'in üç çifti, c boyunca", "c", "Re s", ["Im s ≈ 15,7", "Im s ≈ 30,0", "Im s ≈ 36,4"],
              "(c) $\\Sigma\\,(n + a)^{-s}$: başlangıç a kayınca", "Re s", "Im s", ["a = 1", "a = 0,99", "a = 0,9", "a = 0,8"]),
       "en": ("(a) x² + c·y²: number of zeros off the line (Im s ≤ 40)", "c", "zeros off the line", "one class: all on the line",
              "(b) The three pairs of c = 5, followed in c", "c", "Re s", ["Im s ≈ 15.7", "Im s ≈ 30.0", "Im s ≈ 36.4"],
              "(c) $\\Sigma\\,(n + a)^{-s}$ as the start a moves", "Re s", "Im s", ["a = 1", "a = 0.99", "a = 0.9", "a = 0.8"])}

for lang in ("tr", "en"):
    t = T19[lang]
    fig = plt.figure(figsize=(9, 8.2)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], width_ratios=[1.5, 1])
    ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    ax[0].axhline(0.5, color=GREY, lw=.8)
    ax[0].plot(on60, np.full_like(on60, 0.5), "|", color=BLUE, ms=11, mew=1.1, label=t[3])
    ax[0].plot(np.r_[roots[:, 1], roots[:, 1]], np.r_[roots[:, 0], 1 - roots[:, 0]], "o", color=RED, ms=5, label=t[4])
    ax[0].set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(0, 201), ylim=(-.05, 1.3), yticks=[0, .5, 1], yticklabels=["0", "½", "1"])
    ax[0].legend(loc="upper center", ncol=2, frameon=False)
    ax[1].bar(mid, on_s, width=8, color=BLUE, label=t[8]); ax[1].bar(mid, off_s, width=8, bottom=on_s, color=RED, label=t[9])
    ax[1].set(title=t[5], xlabel=t[6], ylabel=t[7], xlim=(0, 201)); ax[1].legend(loc="upper left")
    share = [tot["on_line"][k] / tot["N"][k] * 100 for k in "ABF"]
    b = ax[2].bar(t[11], share, color=[BLUE, BLUE, RED])
    for rect, k in zip(b, "ABF"):
        ax[2].text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 1.5, f"{tot['on_line'][k]}/{tot['N'][k]}", ha="center")
    ax[2].set(title=t[10], ylim=(0, 115), yticks=[0, 50, 100], yticklabels=["0", "%50" if lang == "tr" else "50%", "%100" if lang == "tr" else "100%"])
    ax[2].legend([b[0], b[2]], t[12], loc="lower left", framealpha=.95)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-euler-product-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)

    t = T20[lang]
    fig = plt.figure(figsize=(9, 9)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.35])
    ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    quiet = [c for c, o in zip(cs, off61) if o == 0]; loud = [(c, o) for c, o in zip(cs, off61) if o]
    ax[0].vlines([c for c, _ in loud], 0, [o for _, o in loud], color=RED, lw=3)
    ax[0].plot([c for c, _ in loud], [o for _, o in loud], "o", color=RED, ms=7)
    ax[0].plot(quiet, [0] * len(quiet), "o", color=GREEN, ms=13, label=t[3], zorder=3)
    for c in quiet: ax[0].text(c, 1.3, f"{c:g}", ha="center", color=GREEN, fontweight="bold")
    ax[0].set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(.6, 8.4), ylim=(-1, 14), xticks=range(1, 9)); ax[0].legend(loc="upper left")
    ax[0].grid(axis="y", alpha=.3)
    for (k, L), col, lab in zip(sorted(loops.items()), [RED, ORANGE, BLUE], t[7]):
        ax[1].plot(L[:, 0], L[:, 1], color=col, lw=2, label=lab); ax[1].plot(L[:, 0], 1 - L[:, 1], color=col, lw=2)
    ax[1].axhline(.5, color=GREY, lw=.8); ax[1].axhline(1, color=GREY, lw=.8, ls=":"); ax[1].axhline(0, color=GREY, lw=.8, ls=":"); ax[1].axvline(5, color=GREY, lw=.8, ls=":"); ax[1].axvline(4, color=GREEN, lw=1.2, ls="--")
    ax[1].set(title=t[4], xlabel=t[5], ylabel=t[6], xlim=(3.8, 6.6), ylim=(-.25, 1.6), yticks=[0, .5, 1], yticklabels=["0", "½", "1"])
    ax[1].legend(loc="upper right", fontsize=10)
    ax[2].axvline(.5, color=GREY, lw=.8)
    for a, col, mk, lab in zip([0.8, 0.9, 0.99, 1.0], [GREY, ORANGE, BLUE, RED], ["s", "^", "o", "_"], t[11][::-1]):
        z = zeros62(a)
        ax[2].plot(z[:, 0], z[:, 1], mk, color=col, ms=14 if mk == "_" else 5.5, mew=2 if mk == "_" else 1,
                   mfc="none" if mk != "_" else col, label=lab)
    ax[2].set(title=t[8], xlabel=t[9], ylabel=t[10], xlim=(-.45, 1.45), ylim=(0, 72), xticks=[0, .5, 1], xticklabels=["0", "½", "1"])
    h, l = ax[2].get_legend_handles_labels(); ax[2].legend(h[::-1], l[::-1], loc="upper center", ncol=4, fontsize=9.5, columnspacing=.8, handletextpad=.3)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-arithmetic-value-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)
    print("ok", lang)
