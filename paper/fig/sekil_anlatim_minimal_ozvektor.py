"""Sekil 17: Weil formunun en kucuk ozvektoru ve zeta sifirlari (KS-57). Ozvektoru yeniden hesaplar (birkac dakika)."""
import json, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "legend.fontsize": 10.5})
import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "code"))
import tohum57_minimal_ozvektor as ks

R = json.loads((ROOT / "audit" / "ks57-results" / "results.json").read_text(encoding="utf-8"))
mp.mp.dps = 120
L, K, w, P = ks.parts()
ev, a, Q, B, A = ks.solve(L, K, w, P)
assert mp.nstr(ev[0], 8) == R["lam_M"][0], "ozdeger KS-57 kaydiyla uyusmuyor"
ts = np.linspace(0.5, 60, 1500)
g = lambda t: mp.fsum(c * mp.sincpi((om + t) * L / (2 * mp.pi)) for c, om in zip(a, w))
gv = np.array([float(mp.log10(abs(g(mp.mpf(float(t)))))) for t in ts])
gv -= gv.max()
gam = np.array([float(x) for x in R["M"]["roots"]])
err = {k: np.array([float(x) for x in R[k]["err"]]) for k in "MFC"}
extra_F = [float(x) for x in R["F"]["roots"] if min(abs(float(x) - gam)) > 0.01]
n = np.arange(1, len(gam) + 1)

T = {"en": ("(a) Transform of the minimal eigenvector (primes ≤ 13 only)", "t", "log₁₀ |ĝ(t)|, scaled",
            "ĝ(t), 120 digits", "zeros of ζ (not used in the construction)",
            "(b) Distance from each zero of ζ to the nearest zero of ĝ", "zero number", "distance",
            "120 digits", "double precision", "control: the prime 13 deleted"),
     "tr": ("(a) En küçük özvektörün dönüşümü (yalnızca 13'e kadarki asallar)", "t", "log₁₀ |ĝ(t)|, ölçekli",
            "ĝ(t), 120 basamak", "ζ'nin sıfırları (kuruluşta kullanılmadı)",
            "(b) ζ'nin her sıfırından ĝ'nin en yakın sıfırına uzaklık", "sıfırın sırası", "uzaklık",
            "120 basamak", "çift duyarlık", "kontrol: 13 asalı silinmiş")}

for lang, t in T.items():
    fig, ax = plt.subplots(2, 1, figsize=(9, 9))
    for i, x in enumerate(gam):
        ax[0].axvline(x, color="#c0392b", lw=1, alpha=.7, label=t[4] if i == 0 else None)
    ax[0].plot(ts, gv, color="#1f5fa8", lw=1.6, label=t[3])
    ax[0].set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(0, 60), ylim=(max(gv.min(), -40) - 1, 1))
    ax[0].legend(loc="lower left")
    ax[1].semilogy(n, err["M"], "o-", color="#1f5fa8", label=t[8])
    ax[1].semilogy(n, err["F"], "s-", color="#7f8c8d", label=t[9])
    ax[1].semilogy(n, err["C"], "^-", color="#c0392b", label=t[10])
    ax[1].set(title=t[5], xlabel=t[6], ylabel=t[7], xticks=n, ylim=(1e-46, 1))
    ax[1].grid(alpha=.3); ax[1].legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-minimal-eigenvector-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang, "extra zeros (double):", extra_F)
