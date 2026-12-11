# Deney — KS-13: abc kalitesi çarpım tablosu lifinde

2026-12-11 · **Kapılar ve iki bozuk kontrol geçti; önkayıtlı iddia P1 çürüdü (%86,4 < %90).**

> [English](../en/21-experiment-seed13-abc-quality.md)

[K] Sonlu sayım, c ≤ 10⁴; rad için tam tamsayı aritmetiği. abc sanısı, Goldbach, Alpöge duyurusu ya da herhangi bir Lean ifadesi sınanmadı.

## Ön kayıt

[Tohum](12-lean-sonrasi-kiyas-tohumlari.md#abc-duyurusundan-sonra-ks-13) · [Protokol](../../audit/ks13-protocol-2026-12-11.md).
Çarpım tablosunun eleği rad(n)'yi topluca verir. Toplama lifi a + b = c üzerinde kalite q = log c / log rad(abc) okunur.
**P1:** q > 1,2 olan üçlülerin en az %90'ında, a, b, c'den en az ikisi için rad(x)/x ≤ 1/10.

## Sonuç

| Kontrol | Sonuç |
|---|---|
| G1: elekten gelen rad = deneme bölmesi, n ≤ 10⁴ | geçti |
| G2: 2 + 3¹⁰·109 = 23⁵, rad = 15042 | geçti, q = 1,6299 |
| **P1:** q > 1,2 olan üçlülerde kural | **19/22 = %86,4 — çürüdü** |
| A: ebob koşulu olmadan 2ᵏ + 2ᵏ = 2ᵏ⁺¹ | q = k + 1, sınırsız büyüyor — beklendiği gibi |
| B: rad yerine n | en büyük q' = 0,613 < 1 — beklendiği gibi |

**Betimsel (eşik yok):** c ≤ 10⁴ için 15.198.742 aralarında asal üçlü var. Bunların 22'sinde q > 1,2, 3'ünde q > 1,4. En yüksek beş üçlü:

| q | a + b = c |
|---|---|
| 1,5679 | 1 + 2·3⁷ = 5⁴·7 |
| 1,4557 | 1 + 2⁵·3·5² = 7⁴ |
| 1,4266 | 3 + 5³ = 2⁷ |
| 1,3607 | 5⁴ + 2¹¹ = 3⁵·11 |
| 1,3376 | 17² + 2⁷·7² = 3⁸ |

q > 1,2 kümesinde "küçük radikalli" sayı adedine göre dağılım: 0 → 1, 1 → 2, 2 → 14, 3 → 5. Aynı kural q > 1,4'te 3/3 tutuyor.

## Neden çürüdü (sonradan, betimsel)

Kuralı tutmayan üç üçlü: (1, 8, 9), (1, 80, 81) ve (1, 512, 513). Üçünde de a = 1, ve 1 vekil tarafından "küçük radikalli" sayılmıyor (rad(1)/1 = 1). Kalan iki sayıdan biri 1/10 eşiğini kıl payı ya da ölçek yüzünden kaçırıyor: 8 = 2³ ve 9 = 3² kuvvetli sayılar ama oranları 1/4 ve 1/3. 513 = 3³·19 için oran 57/513 ≈ 0,111.

Bu tam olarak önkayıtta kırılma noktası olarak yazılan zayıflık: 1/10 eşiği keyfi bir "kuvvetli sayı" vekili ve küçük sayılarda fazla katı. **Eşik sonradan değiştirilmiyor.** P1 çürük olarak kalıyor. Daha iyi bir vekil (örneğin "kuvvetli sayı": her asal böleni en az karesiyle bölen) yeni bir önkayıt ister.

## Ne gösteriyor, ne göstermiyor

- [K] Çarpım tablosu eleği radikali c ≤ 10⁴ boyunca doğru ve ucuz üretiyor (yaklaşık 20 saniyede 15 milyon üçlü). İlk basamağın aleti abc'nin büyüklüğünü okuyabiliyor.
- [K] İki bozuk kontrol ölçümün iki bileşenini doğruluyor. Aralarında asallık koşulu olmadan kalite anlamsız. Kaliteyi taşıyan, sayının kendisi değil radikali.
- [H] 22 üçlünün 19'unda en az iki terim, 1/10 vekiline göre küçük radikalli; q > 1,4'te üçünde de. Yüksek kalite çarpma tarafında (kuvvetlerle dolu sayılarda) yoğunlaşıyor. Ama önkayıtlı nicel iddia tutmadı. "Kalite çarpma yapısından gelir" yorumu bu deneyle kanıtlanmış değil.
- abc veya Goldbach hakkında hiçbir şey söylemiyor. c ≤ 10⁴ bilinen en yüksek kaliteli üçlülerin çoğundan çok küçük.

## Önceki literatür

*Web taraması, 2026-12-11. Çoğu kaynağın yalnızca özeti ya da ikincil anlatımı okundu; tam metinler okunmadı.*

- **abc sanısı:** Masser ve Oesterlé (1985). Kalite q = log c / log rad(abc) standart ölçüdür.
- **Doğrulama üçlüsü:** 2 + 3¹⁰·109 = 23⁵, Reyssat'ın üçlüsüdür (1987, q ≈ 1,62991). Bilinen en yüksek kaliteli üçlü olarak anılır; ikinci sırada de Weger'in üçlüsü var (q ≈ 1,6260). [Wikipedia: abc conjecture](https://www.wikipedia.org/wiki/Abc_conjecture) · [Waldschmidt, abc notları](https://www.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcEnShort.pdf)
- **Yüksek kaliteli üçlü tabloları:** de Smit'in listeleri ve ABC@Home dağıtık hesaplama projesi bu dağılımı c ≤ 10⁴'ün çok ötesinde taramıştır. [abc triples (arXiv 1409.2974)](https://arxiv.org/pdf/1409.2974)
- **Bu deneyin yeri:** q dağılımının kendisi kapsamlı biçimde biliniyor. Yeni olan yalnızca aletin, yani çarpım tablosu eleğinin, merdivenin ilk basamağıyla bağlantısı. P1'deki "kuvvetli sayı" vekilinin literatürde bir karşılığı aranmadı.

Kayıt: protokol `893d4c623d30`, betik `e1575a180147`, 2026-12-11T19:09:50 UTC. [Kod](../../code/tohum13_abc_kalite.py) · [Sonuç](../../audit/ks13-results/results.json)
