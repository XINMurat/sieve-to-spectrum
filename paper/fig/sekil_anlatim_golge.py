"""Sekil 18: kesik cusp'in sifirlari ve y = 1'deki golge (KS-58, KS-59), kayitli sonuclardan."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "legend.fontsize": 10.5})
import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
r8 = json.loads((ROOT / "audit" / "ks58-results" / "results.json").read_text(encoding="utf-8"))
r9 = json.loads((ROOT / "audit" / "ks59-results" / "results.json").read_text(encoding="utf-8"))
half = np.array([float(mp.zetazero(n).imag) / 2 for n in range(1, 30)])
med = lambda key: r9["stats"][key]["median"]
A = [0.125, 0.25, 0.5, 1.0]; mA = [med(f"B1,a={a}") for a in A]
mB = [med(f"B{i},a=0.5") for i in (1, 2, 3)]

T = {"en": ("(a) Zeros on the line Re s = ½, at s = ½ + it", "t", ["γ/2 (Riemann)", "cut at y = 1", "cut at y = 2", "cut at y = 5"],
            "(b) The shift sets the distance", "shift a off the critical line", "median distance (in gaps)",
            "zeros 1–29", "slope 2", "(c) The shadow fades with height (a = ½)", "zeros of ζ used",
            ["1–29", "1001–1100", "10001–10100"], "unrelated points"),
     "tr": ("(a) Re s = ½ doğrusundaki sıfırlar, s = ½ + it", "t", ["γ/2 (Riemann)", "y = 1'de kesik", "y = 2'de kesik", "y = 5'te kesik"],
            "(b) Uzaklığı kaydırma belirliyor", "kritik doğrudan kaydırma a", "ortanca uzaklık (aralık biriminde)",
            "1–29. sıfırlar", "eğim 2", "(c) Gölge yükseklikle soluyor (a = ½)", "kullanılan ζ sıfırları",
            ["1–29", "1001–1100", "10001–10100"], "ilişkisiz noktalar")}

for lang, t in T.items():
    fig = plt.figure(figsize=(9, 8.2)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.1])
    ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    rows = [half] + [np.array(r8["zeros"][y]) for y in "125"]
    for i, (z, c) in enumerate(zip(rows, ["#c0392b", "#1f5fa8", "#7f8c8d", "#95a5a6"])):
        z = z[(z > 5) & (z < 32)]
        ax[0].vlines(z, 3 - i - .38, 3 - i + .38, color=c, lw=2)
    for g in half[(half > 5) & (half < 32)]: ax[0].axvline(g, color="#c0392b", lw=.6, alpha=.35)
    ax[0].set(title=t[0], xlabel=t[1], xlim=(5, 32), ylim=(-.6, 3.6), yticks=[3, 2, 1, 0], yticklabels=t[2])
    ax[1].loglog(A, mA, "o-", color="#1f5fa8", label=t[6])
    ax[1].loglog(A, [mA[0] * (a / A[0]) ** 2 for a in A], "--", color="gray", label=t[7])
    ax[1].set(title=t[3], xlabel=t[4], ylabel=t[5], xticks=A, xticklabels=["⅛", "¼", "½", "1"])
    ax[1].minorticks_off(); ax[1].set_xticks(A); ax[1].set_xticklabels(["⅛", "¼", "½", "1"])
    ax[1].grid(alpha=.3); ax[1].legend()
    ax[2].bar(t[10], mB, color="#1f5fa8"); ax[2].axhline(0.25, color="gray", ls="--", label=t[11])
    ax[2].set(title=t[8], xlabel=t[9], ylim=(0, 0.3)); ax[2].legend(); ax[2].tick_params(axis="x", labelsize=10.5)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-shadow-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
