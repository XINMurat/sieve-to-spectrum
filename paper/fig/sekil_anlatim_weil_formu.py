"""Sekil 16: asal tarafindan Weil formu (KS-55) ve yerlerin paylari (KS-56), kayitli sonuclardan."""
import json
from math import log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "legend.fontsize": 10.5})
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
r = json.loads((ROOT / "audit" / "ks55-results" / "results.json").read_text(encoding="utf-8"))
k = json.loads((ROOT / "audit" / "ks56-results" / "results.json").read_text(encoding="utf-8"))
L = np.array(r["L"]); A = np.array(r["A"]["lam_min"]); B = np.array(r["B_lam_min"])
neg = lambda v: np.where(np.array(v) < -1e-9, -np.array(v), np.nan)

T = {"en": ("(a) Smallest eigenvalue of the Weil form, from the prime side", "window length L (primes up to e^L)",
            "−λ_min (for the true primes: |λ_min|)", "true primes (rounding level)", "20 Cramér models (median, range)",
            "prime 2 deleted", "prime 101 deleted", "prime 10007 deleted", "zero moved off the line by δ = 0.1",
            "δ = 0.01", "δ = 0.001", "(b) On the 19 zero directions", "share of Σλ (%)",
            "(c) On the 158 null directions", "mean per direction", ["primes", "pole", "∞"]),
     "tr": ("(a) Weil formunun en küçük özdeğeri, asal tarafından", "pencere uzunluğu L (e^L'ye kadarki asallar)",
            "−λ_min (gerçek asallarda |λ_min|)", "gerçek asallar (yuvarlama düzeyi)", "20 Cramér modeli (ortanca, aralık)",
            "2 asalı silinmiş", "101 asalı silinmiş", "10007 asalı silinmiş", "doğrudan δ = 0,1 kaydırılmış sıfır",
            "δ = 0,01", "δ = 0,001", "(b) 19 sıfır yönünde", "Σλ içindeki pay (%)",
            "(c) Formun sıfır olduğu 158 yönde", "yön başına ortalama", ["asallar", "kutup", "∞"])}
COL = ["#1f5fa8", "#e08e0b", "#27ae60"]

for lang, t in T.items():
    fig = plt.figure(figsize=(9, 9.2)); gs = fig.add_gridspec(2, 2, height_ratios=[1.45, 1])
    ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    a = ax[0]
    a.fill_between(L[1:], -B.max(0)[1:], -B.min(0)[1:], color="#bdc3c7", alpha=.6)
    a.semilogy(L[1:], -np.median(B, 0)[1:], "-", color="#7f8c8d", lw=2, label=t[4])
    for p, c, lab in (("2", "#c0392b", t[5]), ("101", "#e67e22", t[6]), ("10007", "#f1c40f", t[7])):
        a.semilogy(L, neg(r["C_lam_min"][p]), "o-", color=c, label=lab)
    for d, ls, lab in (("0.1", "-", t[8]), ("0.01", "--", t[9]), ("0.001", ":", t[10])):
        a.semilogy(L, neg(r["D_lam_min"][d]), "s" + ls, color="#8e44ad", ms=4, label=lab)
    a.semilogy(L[1:], np.abs(A[1:]), "D-", color="#1f5fa8", label=t[3])
    for p in (101, 10007): a.axvline(log(p), color="gray", ls=":", lw=1)
    a.set(title=t[0], xlabel=t[1], ylabel=t[2], ylim=(1e-17, 1e3)); a.grid(alpha=.3)
    a.legend(loc="center left", bbox_to_anchor=(0.0, 0.34), fontsize=9.5, ncol=2)
    S = k["S"]["frac"]; N = k["N_mean"]
    ax[1].bar(t[15], [100 * S["primes"], 100 * S["pole"], 100 * S["inf"]], color=COL)
    ax[1].set(title=t[11], ylabel=t[12])
    ax[2].bar(t[15], [N["primes"], N["pole"], N["inf"]], color=COL); ax[2].axhline(0, color="k", lw=.8)
    ax[2].set(title=t[13], ylabel=t[14])
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-weil-form-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
