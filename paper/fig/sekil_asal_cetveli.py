"""Asalların "periyodik cetveli": ne söylüyor, ne söylemiyor (audit/kiyas-2026-12-14-toplam-yigini.md, Y9).

Dört panel:
  A  sayılar 30 sütuna dizili: asallar yalnız 8 sütuna düşer. Sütunun içinde hangi satırın asal olduğu cetvelden okunmaz.
  B  yarış: 4'e bölümünden 3 kalan asalların sayısı eksi 1 kalanların sayısı, x büyürken.
  C  komşular: son basamağı a olan bir asaldan sonra gelen asalın son basamağı b olma oranı.
  D  ikiz asallar: sayılan ile Hardy–Littlewood formülünün öngördüğü.

Çalıştırma: python paper/fig/sekil_asal_cetveli.py   ->   paper/fig/sekil-asal-cetveli-tr.png
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parent
N = 10 ** 7
ROWS = 14                                  # A paneli: 1…420
INK, MUTED = "#1f2933", "#6b7785"
PRIME, INNER, BAN, OPEN = "#d1495b", "#5b84b1", "#e3e7eb", "#f4f7fb"

sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.flatnonzero(sieve)


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8)


fig = plt.figure(figsize=(15.5, 11.2), facecolor="white")

# A: 30 sütunlu cetvel
ax = fig.add_subplot(2, 2, 1)
allowed = [r for r in range(30) if math.gcd(r, 30) == 1]
for row in range(ROWS):
    for r in range(30):
        n = 30 * row + r
        col = PRIME if n > 1 and sieve[n] else OPEN if r in allowed else BAN
        ax.add_patch(Rectangle((r - 0.5, row - 0.5), 1, 1, facecolor=col, edgecolor="white", linewidth=1.0))
        if n > 1 and sieve[n]:
            ax.text(r, row, str(n), fontsize=5.6, color="white", ha="center", va="center")
ax.set_xlim(-0.5, 29.5); ax.set_ylim(ROWS - 0.5, -0.5); ax.set_aspect("equal")
ax.set_xticks(allowed); ax.set_yticks(range(0, ROWS, 2)); ax.set_yticklabels([str(30 * k) for k in range(0, ROWS, 2)])
ax.tick_params(colors=MUTED, labelsize=7.5, length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xlabel("30'a bölümünden kalan (yalnız izinli sütunlar işaretli)", color=INK); ax.set_ylabel("satırın başladığı sayı", color=INK)
ax.set_title("A.  Cetvel: asallar 30 sütunun yalnız 8'inde", fontsize=12, color=INK)
ax.text(0.5, -0.16, "gri: yasak sütun (2, 3 ya da 5'in katı)  ·  açık: izinli sütun, asal değil  ·  kırmızı: asal\n"
        "izinli bir sütunda hangi satırın kırmızı olacağını cetvel söylemez (2, 3, 5 ilk satırdaki istisnalar)",
        transform=ax.transAxes, fontsize=8.6, color=INK, ha="center", va="top")

# B: yarış mod 4
ax = fig.add_subplot(2, 2, 2)
odd = primes[1:]
step = np.where(odd % 4 == 3, 1, -1)
lead = np.cumsum(step)
ax.plot(odd, lead, color=INNER, linewidth=0.7)
ax.axhline(0, color=INK, linewidth=0.8)
ax.fill_between(odd, lead, 0, where=lead < 0, color=PRIME, alpha=0.9)
ax.set_xscale("log"); ax.set_xlim(3, N)
frame(ax)
ax.set_xlabel("x (logaritmik)", color=INK); ax.set_ylabel("π(x; 4, 3) − π(x; 4, 1)", color=INK)
ax.set_title("B.  Yarış: 3 kalanlılar neredeyse hep önde", fontsize=12, color=INK)
n3, n1 = int((odd % 4 == 3).sum()), int((odd % 4 == 1).sum())
below = odd[lead < 0]
ax.text(0.03, 0.95, f"10⁷'de: 3 kalanlı {n3:,}, 1 kalanlı {n1:,}\nfark sıfırın altına ilk kez {below[0]:,}'de iniyor".replace(",", " "),
        transform=ax.transAxes, fontsize=9, color=INK, va="top")
ax.text(0.5, -0.16, "eğri sıfırın üstünde: 3 kalanlı asallar daha çok  ·  kırmızı: 1 kalanlıların öne geçtiği kısa aralıklar\n"
        "iki sınıf uzun vadede eşit dolar; eğilim küçük ama ısrarlı (Chebyshev eğilimi)",
        transform=ax.transAxes, fontsize=8.6, color=INK, ha="center", va="top")

# C: son basamak geçişleri
ax = fig.add_subplot(2, 2, 3)
digits = [1, 3, 7, 9]
p = primes[3:]                              # 7'den sonrası: son basamak 1, 3, 7, 9
a, b = p[:-1] % 10, p[1:] % 10
mat = np.array([[np.sum((a == i) & (b == j)) for j in digits] for i in digits], dtype=float)
share = mat / mat.sum(axis=1, keepdims=True)
im = ax.imshow(share, cmap="Blues", vmin=0.12, vmax=0.36)
for i in range(4):
    for j in range(4):
        ax.text(j, i, f"%{100 * share[i, j]:.1f}".replace(".", ","), ha="center", va="center", fontsize=11,
                color="white" if share[i, j] > 0.27 else INK)
ax.set_xticks(range(4)); ax.set_xticklabels(digits); ax.set_yticks(range(4)); ax.set_yticklabels(digits)
ax.tick_params(colors=MUTED, labelsize=10, length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xlabel("sonraki asalın son basamağı", color=INK); ax.set_ylabel("asalın son basamağı", color=INK)
ax.set_title("C.  Komşular: aynı son basamak daha seyrek", fontsize=12, color=INK)
ax.text(0.5, -0.16, "bağımsız olsalardı her kutu %25 olurdu  ·  köşegen (aynı basamak) hep en düşük\n10⁷'ye kadarki ardışık asal çiftleri (Lemke Oliver–Soundararajan etkisi)",
        transform=ax.transAxes, fontsize=8.6, color=INK, ha="center", va="top")

# D: ikiz asallar
ax = fig.add_subplot(2, 2, 4)
c2 = float(np.prod(1 - 1 / (primes[1:][primes[1:] < 10 ** 6].astype(float) - 1) ** 2))
tw = primes[:-1][np.diff(primes) == 2]
xs = np.logspace(2, 7, 60)
counted = np.searchsorted(tw, xs)
grid = np.arange(2, N + 1, dtype=float)
cum = np.cumsum(1 / np.log(grid) ** 2)
pred = 2 * c2 * cum[np.minimum(xs.astype(int) - 2, len(cum) - 1)]
ax.plot(xs, pred, color=MUTED, linewidth=1.3, linestyle="--", label="Hardy–Littlewood öngörüsü")
ax.plot(xs, counted, "o", color=INNER, markersize=4, label="sayılan ikiz asal çifti")
ax.set_xscale("log"); ax.set_yscale("log")
frame(ax)
ax.legend(frameon=False, fontsize=9, loc="upper left")
ax.set_xlabel("x (logaritmik)", color=INK); ax.set_ylabel("x'e kadarki ikiz asal çifti", color=INK)
ax.set_title("D.  Örüntü sıklığı öngörülebiliyor", fontsize=12, color=INK)
ax.text(0.97, 0.06, f"10⁷'de sayılan: {len(tw):,}\nöngörü: {round(2 * c2 * cum[-1]):,}".replace(",", " "), transform=ax.transAxes,
        fontsize=9.5, color=INK, ha="right", va="bottom")
ax.text(0.5, -0.16, "formül kaç ikiz olacağını söyler, hangilerinin ikiz olacağını değil\nöngörü kanıtlanmış değil, bir sanı",
        transform=ax.transAxes, fontsize=8.6, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.06, right=0.98, top=0.96, bottom=0.09, wspace=0.2, hspace=0.42)
out = OUT / "sekil-asal-cetveli-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name, below[0], n3, n1, len(tw), round(2 * c2 * cum[-1]))
