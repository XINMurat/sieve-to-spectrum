"""Makale Sekil 15 / anlatim Sekil L: Björner deliklerinin çubukları ve eğri üzerinde α (KS-40, KS-41)."""
import json, sys
from math import log
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sympy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from tohum40_bjorner_kalicilik import run  # noqa: E402

NB = 150
r = run(2 * NB)
assert r["match"] is False and r["extra"] == [[-1, 1, 2]] and r["missing"] == []  # KS-40: only the b = 1 bar
bars = sorted((b, d) for b in range(3, NB + 1, 2) if all(e == 1 for e in sympy.factorint(b).values())
              for d in [len(sympy.factorint(b)) - 1])
K = json.loads((ROOT / "audit/ks41-results/results.json").read_text(encoding="utf-8"))["curves"]
Ds = list(range(2, 15))
def alpha_term(D, al):
    return -sum(sympy.mobius(D // e) * round(2 * (al ** e).real) for e in sympy.divisors(D)) / D
diff = {}
for name, al in (("E1", complex(-1, 1)), ("E2", complex(0, 2 ** 0.5))):
    rows = {x["D"]: x for x in K[name]["rows"]}
    diff[name] = [rows[D]["betti"].get("0", 0) - rows[D]["alpha_free"].get("0", 0) for D in Ds]
    assert all(abs(v - alpha_term(D, al)) < 1e-9 for v, D in zip(diff[name], Ds))
COL = ["#1f5fa8", "#e67e22", "#27ae60", "#8e44ad"]
T = {"en": ("(a) Björner's holes over ℤ: every bar is [b, 2b)", "log n", "odd squarefree b (in order)",
            "dimension", "holes alive at n = 100", "×3: shift by log 3",
            "(b) Over an elliptic curve: β₀(D) minus the ℙ¹ count", "degree D", "difference",
            "E1 (a = −2)", "E2 (a = 0)", "−(1/D) Σ μ(D/e)·2Re(αᵉ)"),
     "tr": ("(a) ℤ üzerinde Björner delikleri: her çubuk [b, 2b)", "log n", "tek karesiz b (sırayla)",
            "boyut", "n = 100'de yaşayan delikler", "×3: log 3 kadar kaydırma",
            "(b) Eliptik eğri üzerinde: β₀(D) eksi ℙ¹ sayımı", "derece D", "fark",
            "E1 (a = −2)", "E2 (a = 0)", "−(1/D) Σ μ(D/e)·2Re(αᵉ)")}
for lang, t in T.items():
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.25, 1]})
    seen = set(); ypos = {}
    for i, (b, d) in enumerate(bars):
        ypos[b] = i
        ax[0].plot([log(b), log(2 * b)], [i, i], color=COL[d], lw=2.2, label=f"{t[3]} {d}" if d not in seen else None)
        seen.add(d)
    ax[0].axvline(log(100), color="#c0392b", ls="--", lw=1, label=t[4])
    ax[0].annotate("", xy=(log(15), ypos[15]), xytext=(log(5), ypos[5]),
                   arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    ax[0].text(log(5) + 0.05, (ypos[5] + ypos[15]) / 2 + 1.5, t[5], fontsize=8)
    ax[0].set(title=t[0], xlabel=t[1], ylabel=t[2]); ax[0].legend(fontsize=8, loc="lower right")
    for name, c, lab in (("E1", "#1f5fa8", t[9]), ("E2", "#e67e22", t[10])):
        ax[1].plot(Ds, diff[name], "o", color=c, label=lab)
        ax[1].plot(Ds, [alpha_term(D, complex(-1, 1) if name == "E1" else complex(0, 2 ** 0.5)) for D in Ds],
                   "-", color=c, lw=0.8, alpha=0.6)
    ax[1].plot([], [], "-", color="grey", label=t[11]); ax[1].axhline(0, color="grey", lw=0.6)
    ax[1].set(title=t[6], xlabel=t[7], ylabel=t[8]); ax[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(Path(__file__).resolve().parent / f"explainer-holes-{lang}.png", dpi=150)
print("ok", len(bars), diff)
