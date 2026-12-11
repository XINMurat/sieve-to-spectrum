"""Şekil 5 / Figure 5: abc kalitesi, ℤ'de (c ≤ 10⁴) ve 𝔽₂[t]'de (derece ≤ 10).
ℤ: q = log c / log rad(abc). 𝔽₂[t]: q_F = max deg / deg rad(abc). Elekler KS-13 ve KS-14b ile aynı."""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from tohum13_abc_kalite import rad_sieve  # noqa: E402

N = 10_000
rad = rad_sieve(N)
lr = np.log(rad.astype(float))
qs = []
for c in range(3, N + 1):
    a = np.arange(1, (c + 1) // 2); b = c - a
    k = np.gcd(a, b) == 1
    a, b = a[k], b[k]
    qs.append(math.log(c) / (lr[a] + lr[b] + lr[c]))
qZ = np.concatenate(qs)
print("Z:", len(qZ), "q>1:", int((qZ > 1).sum()), "max %.4f" % qZ.max())


def field_q(p, D):
    M = p ** (D + 1)
    codes = np.arange(M)
    dig = np.stack([(codes // p**i) % p for i in range(D + 1)], axis=1)
    nz = dig != 0
    deg = np.where(nz.any(1), D - np.argmax(nz[:, ::-1], axis=1), -1)
    lead = dig[codes, np.maximum(deg, 0)]
    pw = p ** np.arange(D + 1)

    def mul(f, gs):
        out = np.zeros((len(gs), D + 1), dtype=np.int64)
        for i, fi in enumerate(f):
            if fi:
                out[:, i:] += fi * gs[:, : D + 1 - i]
        return (out % p) @ pw

    spf = np.full(M, -1); quot = np.full(M, -1); irr = []
    for k in range(1, D + 1):
        for f in np.nonzero((deg == k) & (lead == 1))[0]:
            if spf[f] != -1:
                continue
            irr.append(int(f))
            g = np.nonzero((deg >= 0) & (deg <= D - k))[0]
            h = mul(dig[f], dig[g]); fresh = spf[h] == -1
            spf[h[fresh]] = f; quot[h[fresh]] = g[fresh]
    idx = {f: i for i, f in enumerate(irr)}
    W = (len(irr) + 63) // 64
    mask = np.zeros((M, W), dtype=np.uint64); drad = np.zeros(M, dtype=np.int64)
    for h in range(1, M):
        x, fs = h, set()
        while deg[x] > 0:
            fs.add(int(spf[x])); x = quot[x]
        for f in fs:
            mask[h, idx[f] // 64] |= np.uint64(1) << np.uint64(idx[f] % 64)
        drad[h] = sum(int(deg[f]) for f in fs)
    dz = ~(((dig[:, 1:] * (np.arange(1, D + 1) % p)) % p) != 0).any(1)
    good, bad = [], []
    for a in range(1, M):
        b = np.arange(a + 1, M)
        c = ((dig[a] + dig[b]) % p) @ pw
        k = c != 0; b, c = b[k], c[k]
        cop = ~((mask[a] & mask[b]) != 0).any(1); b, c = b[cop], c[cop]
        mdeg = np.maximum(np.maximum(deg[a], deg[b]), deg[c]); dr = drad[a] + drad[b] + drad[c]
        allz = dz[a] & dz[b] & dz[c]; ok = dr > 0
        good.append(mdeg[ok & ~allz] / dr[ok & ~allz]); bad.append(mdeg[ok & allz] / dr[ok & allz])
    return np.concatenate(good), np.concatenate(bad)


qF, qP = field_q(2, 10)
print("F2: %d triples, max %.4f; p-th powers: %d, max %.4f" % (len(qF), qF.max(), len(qP), qP.max()))

T = {"en": ("ℤ: coprime a + b = c, c ≤ 10⁴", "quality q = log c / log rad(abc)", "number of triples (log scale)",
            "𝔽₂[t]: coprime a + b = c, degree ≤ 10", "quality q = max deg / deg rad(abc)",
            "nonzero derivative (Mason–Stothers applies)", "all three are squares (derivative zero)", "q = 1"),
     "tr": ("ℤ: aralarında asal a + b = c, c ≤ 10⁴", "kalite q = log c / log rad(abc)", "üçlü sayısı (log ölçek)",
            "𝔽₂[t]: aralarında asal a + b = c, derece ≤ 10", "kalite q = max der / der rad(abc)",
            "türev sıfır değil (Mason–Stothers geçerli)", "üçü de kare (türev sıfır)", "q = 1")}
for lang in (sys.argv[1:] or ["en", "tr"]):
    t = T[lang]
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True, gridspec_kw={"width_ratios": [1, 1.25]})
    bins = np.linspace(0, 2.2, 89)
    a.hist(qZ, bins=bins, color="#1f5fa8")
    a.hist(qZ[qZ > 1], bins=bins, color="#c0392b")
    bins2 = np.linspace(0, 4.2, 169)
    b.hist(qF, bins=bins2, color="#1f5fa8", label=t[5])
    b.hist(qP, bins=bins2, color="#c0392b", alpha=0.85, label=t[6])
    for ax in (a, b):
        ax.axvline(1, color="black", lw=1.2, ls="--"); ax.set_yscale("log")
    a.set_xlim(0, 2.2); b.set_xlim(0, 4.2)
    a.text(1.03, 1e5, t[7], fontsize=10)
    a.set_title(t[0], fontsize=12); a.set_xlabel(t[1], fontsize=11); a.set_ylabel(t[2], fontsize=11)
    b.set_title(t[3], fontsize=12); b.set_xlabel(t[4], fontsize=11); b.legend(fontsize=9.5, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / f"figure5-{lang}.png", dpi=150); plt.close(fig)
    print("ok", lang)
