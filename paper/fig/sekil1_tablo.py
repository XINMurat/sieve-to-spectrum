"""Şekil 1 / Figure 1: çarpım tablosu, asal boşluklar, M_12 lifi ve A_14 ters köşegeni."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N = 30
OUT = Path(__file__).resolve().parent
lang = sys.argv[1] if len(sys.argv) > 1 else "en"
T = {"en": ("Rows and columns 2…30; shaded columns on the bottom strip: primes ≤ 30 (never a cell value)",
            "fiber M₁₂ (ij = 12)", "anti-diagonal A₁₄ (i + j = 14)", "hyperbola ij = 30", "primes: gaps of the table"),
     "tr": ("Satır ve sütunlar 2…30; alt şeritte gölgeli sütunlar: 30'a kadar asallar (hiçbir hücrenin değeri değil)",
            "M₁₂ lifi (ij = 12)", "A₁₄ ters köşegeni (i + j = 14)", "ij = 30 hiperbolü", "asallar: tablonun boşlukları")}[lang]

vals = np.array([[i * j for j in range(2, N + 1)] for i in range(2, N + 1)])
fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 8.2), gridspec_kw={"height_ratios": [7, 0.6]})
ax.imshow(np.log(vals), cmap="Greys", alpha=0.25, origin="upper", extent=(1.5, N + 0.5, N + 0.5, 1.5))
fi, fj = zip(*[(i, j) for i in range(2, N + 1) for j in range(2, N + 1) if i * j == 12])
ax.scatter(fj, fi, s=90, color="#c0392b", label=T[1], zorder=3)
ai, aj = zip(*[(i, 14 - i) for i in range(2, 13)])
ax.plot(aj, ai, color="#2471a3", lw=2, label=T[2], zorder=2)
hx = np.linspace(2, 15, 200)
ax.plot(hx, 30 / hx, color="#27ae60", lw=2, ls="--", label=T[3], zorder=2)
ax.set_xlabel("j"); ax.set_ylabel("i"); ax.set_aspect("equal")
ax.legend(loc="lower right", fontsize=9)
present = set(vals.ravel())
primes = [n for n in range(2, N + 1) if all(n % k for k in range(2, int(n**0.5) + 1))]
assert not any(p in present for p in primes)
for n in range(2, N + 1):
    bx.add_patch(plt.Rectangle((n - 0.5, 0), 1, 1, color="#e67e22" if n in primes else "#eeeeee"))
    bx.text(n, 0.5, str(n), ha="center", va="center", fontsize=6)
bx.set_xlim(1.5, N + 0.5); bx.set_ylim(0, 1); bx.axis("off"); bx.set_title(T[4], fontsize=9)
fig.suptitle(T[0], fontsize=9)
fig.tight_layout()
fig.savefig(OUT / f"figure1-{lang}.png", dpi=150)
print("ok", lang)
