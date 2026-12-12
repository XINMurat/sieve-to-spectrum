"""KS-40: Björner kompleksinin kalıcılık çubukları; bkz. audit/ks40-protocol-2026-12-13.md."""
import hashlib, json, platform
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import sympy
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks40-results" / "results.json"
PROT = ROOT / "audit" / "ks40-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def run(N):
    simp = [(1, ())]
    for m in range(2, N + 1):
        f = sympy.factorint(m)
        if all(e == 1 for e in f.values()):
            simp.append((m, tuple(sorted(f))))
    idx = {s: i for i, (_, s) in enumerate(simp)}
    low, cols, paired, bars = {}, [], set(), []
    for j, (v, s) in enumerate(simp):
        c = 0
        for i in range(len(s)):
            c |= 1 << idx[s[:i] + s[i + 1:]]
        while c and (c.bit_length() - 1) in low:
            c ^= cols[low[c.bit_length() - 1]]
        cols.append(c)
        if c:
            b = c.bit_length() - 1
            low[b] = j; paired.add(b); paired.add(j)
            bars.append((len(simp[b][1]) - 1, simp[b][0], v))
    for j, (v, s) in enumerate(simp):
        if j not in paired:
            bars.append((len(s) - 1, v, None))
    pred = []
    for v, s in simp:
        if v > 1 and v % 2 == 1:
            pred.append((len(s) - 1, v, 2 * v if 2 * v <= N else None))
    got, want = Counter(bars), Counter(pred)
    inf = Counter(d for d, _, e in bars if e is None)
    thm = Counter(len(s) - 1 for v, s in simp if v % 2 and N / 2 < v)
    return {"N": N, "n_simplices": len(simp), "n_bars": len(bars), "match": got == want,
            "extra": [list(x) for x in (got - want)][:20], "missing": [list(x) for x in (want - got)][:20],
            "betti_from_bars": dict(inf), "betti_thm31": dict(thm), "gate": inf == thm}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)),
           "runs": [run(3000), run(20000)]}
    res["D1"] = all(r["match"] for r in res["runs"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in res["runs"]:
        print({k: r[k] for k in ("N", "n_simplices", "n_bars", "match", "gate", "betti_from_bars")}, r["extra"][:5], r["missing"][:5])
    print("D1:", res["D1"])

if __name__ == "__main__":
    main()
