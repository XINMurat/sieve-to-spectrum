# Deney — KS-10: Stepanov yönteminin parçaları (daraltılmış)

2026-11-29 · **Dört parçanın dördü geçti. Yöntemin kendisi (yardımcı polinomun kurulumu) koşulmadı.**

> [English](../en/18-experiment-seed10-stepanov-ingredients.md)

[K] 𝔽_p üzerinde tam aritmetik. Kapsam koşmadan önce daraltıldı: tam kurulum, sınırın anlamlı olduğu bir p için on binlerce bilinmeyenli bir
doğrusal sistem istiyor. Bu turda yöntemin dayandığı dört parça sınandı.

## Ön kayıt ve bir düzeltme

[Protokol](../../audit/ks10-protocol-2026-11-29.md). İlk koşu **ölçüm kapısında durdu**: protokoldeki "bilinen" değer yanlıştı (y² = x³ + x + 1 için
𝔽₅'te N = 5 yazılmıştı; elle sayım 9). Araç doğruydu. Değer, hiçbir hedef koşmadan önce tarihli bir ekle düzeltildi; başarısız koşu
`ks10-results/results-gate-failed-1.json` olarak saklandı.

## Sonuç

| Parça | Sonuç |
|---|---|
| Türev p'inci kuvvetleri öldürür: (X^(jp))' = 0, (X^(jp+1))' ≠ 0 | 9/9 |
| Kareler kümesinde x^((p−1)/2) = 1, x^p = x; kare olmayanlarda −1 | 6/6 |
| Π(X − s)^ℓ derecesi ℓ·|S|, mertebe tam ℓ | 9/9 |
| Hasse: 5 ≤ p ≤ 200, dört eğri ailesi, (N − p − 1)² ≤ 4p | 173/173; en büyük oran 0,992 |

## Ne gösteriyor, ne göstermiyor

Stepanov'un argümanının dört taşı tam aritmetikte yerinde: p'inci kuvvetler türevde kaybolur, nokta kümesinde yardımcı koordinatlar sabittir,
yüksek mertebeli sıfırlar sayıyı dereceyle sınırlar, ve sayılan küme Hasse sınırına uyar. **Sınırın kendisi bu parçalardan kurulmadı**; bu açık kalıyor.
Kayıt: protokol `7607c263a3a7`, betik `db6bb58648d9`, 2026-11-29T20:48:55 UTC.
[Kod](../../code/tohum10_stepanov_parcalari.py) · [Sonuç](../../audit/ks10-results/results.json)
