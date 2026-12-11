"""Her audit/*-results/*.json kaydındaki protokol ve betik hash'lerini depodaki dosyalarla karşılaştırır.

Kullanım: python -I code/hash_dogrula.py   (depo kökünden; eşleşmeyen varsa çıkış kodu 1)
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Bilinen istisna: KS-10'un ilk denemesi kapıda kaldı; protokol sonra düzeltildi ve yeniden koşuldu.
EXPECTED_STALE = {"audit/ks10-results/results-gate-failed-1.json"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    files = {}
    for p in list((ROOT / "audit").glob("*.md")) + list((ROOT / "code").glob("*.py")):
        files[hashlib.sha256(p.read_bytes()).hexdigest()] = p.relative_to(ROOT).as_posix()
    bad = 0
    for r in sorted((ROOT / "audit").glob("ks*-results/*.json")):
        rel = r.relative_to(ROOT).as_posix()
        d = json.loads(r.read_text(encoding="utf-8"))
        if "protocol_sha256" not in d:
            continue
        hits = [files.get(d.get(k)) for k in ("protocol_sha256", "script_sha256")]
        ok = all(hits)
        tag = "ok" if ok else ("beklenen (eski deneme)" if rel in EXPECTED_STALE else "EŞLEŞMEDİ")
        bad += not ok and rel not in EXPECTED_STALE
        print(f"{tag:24} {rel}  ->  {hits[0]} | {hits[1]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
