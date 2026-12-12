"""Sekil 6: zeta sifirlarinin cift korelasyonu ve form faktoru (KS-17 ciktilarindan)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
R = ROOT / "audit" / "ks17-results"
z = np.load(R / "zeta_curves.npz")
g = np.load(R / "gue_curves.npz")

T = {"en": ("(a) Pair correlation of 22 491 zeros (0 < γ ≤ 20 000)", "distance u (in mean spacings)", "density of pairs",
            "zeros of ζ", "GUE: 1 − (sin πu / πu)²", "independent points (Poisson)",
            "(b) Form factor: ramp and plateau", "τ", "K(τ)", "zeros of ζ", "GUE matrices (10 × 1000 eigenvalues)",
            "ramp: primes one at a time (Montgomery)", "plateau: prime pairs, Hardy–Littlewood (Bogomolny–Keating)"),
     "tr": ("(a) 22 491 sıfırın çift korelasyonu (0 < γ ≤ 20 000)", "uzaklık u (ortalama aralık biriminde)", "çift yoğunluğu",
            "ζ'nin sıfırları", "GUE: 1 − (sin πu / πu)²", "bağımsız noktalar (Poisson)",
            "(b) Form faktörü: rampa ve plato", "τ", "K(τ)", "ζ'nin sıfırları", "GUE matrisleri (10 × 1000 özdeğer)",
            "rampa: asallar tek tek (Montgomery)", "plato: asal çiftleri, Hardy–Littlewood (Bogomolny–Keating)")}

for lang, t in T.items():
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.8))
    u = np.linspace(0, 3, 400)
    ax[0].bar(z["pc_u"], z["pc"], width=0.1, color="#9ec3e6", edgecolor="#4a7fb0", label=t[3])
    ax[0].plot(u, 1 - np.sinc(u) ** 2, color="#c0392b", lw=2, label=t[4])
    ax[0].axhline(1, color="gray", ls="--", lw=1.2, label=t[5])
    ax[0].set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(0, 3), ylim=(0, 1.35))
    ax[0].legend(loc="lower right", fontsize=9)

    tau = np.linspace(0, 2.5, 400)
    ax[1].axvspan(0, 1, color="#f3e6c8", alpha=.6, label=t[11])
    ax[1].axvspan(1, 2.5, color="#d9ead3", alpha=.6, label=t[12])
    ax[1].plot(g["ff_tau"], g["ff"], "s", ms=4, color="#7f8c8d", label=t[10])
    ax[1].plot(z["ff_tau"], z["ff"], "o", ms=5, color="#1f5fa8", label=t[9])
    ax[1].plot(tau, np.minimum(tau, 1), color="#c0392b", lw=2)
    ax[1].set(title=t[6], xlabel=t[7], ylabel=t[8], xlim=(0, 2.5), ylim=(0, 1.4))
    ax[1].legend(loc="lower right", fontsize=8.5)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"figure6-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
