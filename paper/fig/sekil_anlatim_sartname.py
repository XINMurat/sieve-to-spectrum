"""Sekil 21 ve 22: sessiz araliklar ve merdiven (KS-63, KS-64); sartname izgarasi. Kayitli sonuclardan."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "legend.fontsize": 10.5})
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
load = lambda k: json.loads((ROOT / "audit" / f"ks{k}-results" / "results.json").read_text(encoding="utf-8"))
r57, r63, r64 = load(57), load(63), load(64)
BLUE, RED, GREY, GREEN, ORANGE = "#1f5fa8", "#c0392b", "#7f8c8d", "#2e8b57", "#e67e22"

# KS-63
OFF = r63["offsets"]
SIDES = [("1", 1), ("2", -1), ("2", 1), ("3", -1), ("3", 1), ("4", -1), ("4", 1), ("7", -1), ("7", 1)]
by = {(r["c0"], r["delta"], r["side"]): r["off_line"] for r in r63["rows"]}
grid = np.array([[by[(c0, d, sg)] for d in OFF] for c0, sg in SIDES])

# KS-57, KS-64
W = {"log 6": next(r for r in r64["rows"] if r["name"] == "log6" and "roots" in r),
     "log 30": next(r for r in r64["rows"] if r["name"] == "log30" and "roots" in r)}
lam = {"log 6": [float(x) for x in W["log 6"]["lam"]], "log 14": [float(x) for x in r57["lam_M"]],
       "log 30": [float(x) for x in W["log 30"]["lam"]]}
err = {"log 6": W["log 6"]["log10_err"], "log 14": [np.log10(float(x)) for x in r57["M"]["err"]],
       "log 30": W["log 30"]["log10_err"]}
assert all(sum(1 for x in v if x > 0.5) == 14 for v in lam.values())
COL = {"log 6": ORANGE, "log 14": BLUE, "log 30": RED}

T21 = {"tr": ("(a) Tek sınıflı değerlerin çevresinde doğru dışındaki sıfır sayısı", "değerden uzaklık",
              ["1'in üstü", "2'nin altı", "2'nin üstü", "3'ün altı", "3'ün üstü", "4'ün altı", "4'ün üstü", "7'nin altı", "7'nin üstü"],
              "(b) Her sıfırın okunma hatası", "sıfırın sırası k", "log₁₀ hata", "pencere L = ",
              "(c) Formun özdeğerleri", "özdeğerin sırası", "log₁₀ özdeğer", "14 büyük özdeğer"),
       "en": ("(a) Zeros off the line around the one-class values", "distance from the value",
              ["above 1", "below 2", "above 2", "below 3", "above 3", "below 4", "above 4", "below 7", "above 7"],
              "(b) Error in reading each zero", "index k of the zero", "log₁₀ error", "window L = ",
              "(c) Eigenvalues of the form", "index of the eigenvalue", "log₁₀ eigenvalue", "14 large eigenvalues")}

CL = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"]
T22 = {"tr": ("Şartname: her adayın düştüğü madde",
              ["açık\nformül", "karenin\nnedeni", "Euler\nçarpımı", "her asal\ngerekli", "∞ da\nbir yer",
               "operatör\netki eder", "kesmeyle\noynamaz", "pencerede\nsayım", "eğrilerde\nkesişim"],
              ["Yalnızca simetri (x² + 5y²)", "Tam sayılara yakın dizi (a ≠ 1)", "Yakın ızgara (x² + c·y²)",
               "Kesik modüler yüzey", "Björner'in delikleri", "Rastgele asallar"],
              ["burada düştü", "form negatif ölçüldü", "bu aletlerle sınanamıyor", "sınanmadı"]),
       "en": ("The specification: the clause each candidate fails",
              ["explicit\nformula", "reason for\nthe square", "Euler\nproduct", "every prime\nneeded", "∞ is\na place",
               "operator\nacts", "fixed\nunder a cut", "count in\na window", "curves:\nintersection"],
              ["Symmetry alone (x² + 5y²)", "A sequence near the integers (a ≠ 1)", "A nearby grid (x² + c·y²)",
               "The cut-off modular surface", "Björner's holes", "Random primes"],
              ["fails here", "form measured negative", "not testable on these instruments", "not tested"])}
FAIL = {0: 2, 1: 2, 2: 2, 3: 6, 4: 5}          # aday -> madde (0 tabanli)

for lang in ("tr", "en"):
    t = T21[lang]
    fig = plt.figure(figsize=(9, 9)); gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1])
    ax = [fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    cmap = ListedColormap(["#2e8b57", "#f6c9a0", "#ef9a6a", "#dd6b4d", "#c0392b", "#8e2418"])
    norm = BoundaryNorm([-.5, .5, 2.5, 4.5, 6.5, 8.5, 12.5], cmap.N)
    ax[0].imshow(grid, cmap=cmap, norm=norm, aspect="auto")
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            ax[0].text(j, i, str(grid[i, j]), ha="center", va="center", color="white" if grid[i, j] == 0 or grid[i, j] >= 6 else "black", fontweight="bold")
    ax[0].set(title=t[0], xlabel=t[1], xticks=range(len(OFF)), xticklabels=[d.replace(".", ",") if lang == "tr" else d for d in OFF],
              yticks=range(len(SIDES)), yticklabels=t[2])
    for y in (0.5, 2.5, 4.5, 6.5): ax[0].axhline(y, color="white", lw=3)
    k = np.arange(1, 14)
    for name in ("log 6", "log 14", "log 30"):
        ax[1].plot(k, err[name], "o-", color=COL[name], label=t[6] + name)
        ax[2].plot(range(1, len(lam[name]) + 1), np.log10(lam[name]), "o-", ms=4, color=COL[name], label=name)
    ax[1].axhline(-3, color=GREY, ls="--", lw=1)
    ax[1].set(title=t[3], xlabel=t[4], ylabel=t[5], xticks=[1, 4, 7, 10, 13]); ax[1].grid(alpha=.3); ax[1].legend(loc="lower right", fontsize=9.5)
    ax[2].axhspan(np.log10(0.5), 1, color=GREEN, alpha=.18, label=t[10])
    ax[2].set(title=t[7], xlabel=t[8], ylabel=t[9], ylim=(-74, 4)); ax[2].grid(alpha=.3); ax[2].legend(loc="lower right", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-quiet-ladder-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)

    t = T22[lang]
    fig, a = plt.subplots(figsize=(10.5, 4.8))
    nr, nc = len(t[2]), len(CL)
    for i in range(nr):
        for j in range(nc):
            if j == 1 and i == 5: fc, hatch = "#8e2418", None
            elif FAIL.get(i) == j: fc, hatch = RED, None
            elif j in (1, 8): fc, hatch = "#d9d9d9", "///"
            else: fc, hatch = "#f2f2f2", None
            a.add_patch(plt.Rectangle((j, nr - 1 - i), 1, 1, fc=fc, ec="white", lw=2, hatch=hatch))
            if fc in (RED, "#8e2418"): a.text(j + .5, nr - .5 - i, "✕", ha="center", va="center", color="white", fontsize=15, fontweight="bold")
    a.set(xlim=(0, nc), ylim=(0, nr), xticks=np.arange(nc) + .5, yticks=np.arange(nr) + .5, yticklabels=t[2][::-1], title=t[0])
    a.set_xticklabels([f"{c}\n{n}" for c, n in zip(CL, t[1])], fontsize=9); a.xaxis.tick_top(); a.tick_params(length=0)
    for s in a.spines.values(): s.set_visible(False)
    h = [plt.Rectangle((0, 0), 1, 1, fc=RED), plt.Rectangle((0, 0), 1, 1, fc="#8e2418"),
         plt.Rectangle((0, 0), 1, 1, fc="#d9d9d9", hatch="///", ec="white"), plt.Rectangle((0, 0), 1, 1, fc="#f2f2f2", ec="#cccccc")]
    a.legend(h, t[3], loc="upper center", bbox_to_anchor=(.5, -.03), ncol=4, frameon=False, fontsize=10)
    a.title.set_position((.5, 1.0)); a.set_title(t[0], pad=52)
    fig.tight_layout()
    fig.savefig(ROOT / "paper" / "fig" / f"explainer-specification-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)
    print("ok", lang)
