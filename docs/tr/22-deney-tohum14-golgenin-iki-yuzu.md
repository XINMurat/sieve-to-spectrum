# Deney — KS-14a/b: gölgenin iki yüzü

2026-12-11 · **KS-14a:** kapılar, A1 ve A2 geçti; **kontrol A3 kontrol işlevi görmedi** (tasarım hatası). **KS-14b:** bütün kapılar ve hedefler geçti.

> [English](../en/22-experiment-seed14-two-faces-of-the-shadow.md)

[K] Sonlu sayımlar ve bir spektrum gözlemi. RH, ℤ'deki abc ya da Alpöge duyurusu sınanmadı.

## Neden iki deney

"Sayılar birer gölge ise" sorusunun iki yüzü var. ℤ tarafında radikallere yalnızca ortalama olarak, yani Dirichlet serisi ve Euler çarpımı üzerinden ulaşılabiliyor (KS-14a). Eğri tarafında, yani 𝔽_p[t]'de, abc bir teorem (Mason–Stothers) ve sınır tek tek üçlüler için keskin (KS-14b). İki deneyde de aynı alet kullanıldı: çarpım tablosu eleği.

Tohumlar: [12. yazı](12-lean-sonrasi-kiyas-tohumlari.md#abc-sonrası-ks-14ab) · [YAML](../kiyas-seeds-2026-12-11-ks14.yaml).

## KS-14a — radikal toplamının spektrumu

[Protokol](../../audit/ks14a-protocol-2026-12-11.md). Önkayıttaki türetme (elle yapıldı, literatürle karşılaştırılmadı): Σ rad(n) n⁻ˢ = ζ(s−1)·G(s) ve G(s) = H(s)/ζ(2s−2). Buna göre E(x) = Σ_{n≤x} rad(n) − C x²/2 içinde, RH altında, x^{5/4}·cos((γ/2) log x) salınımları beklenir.

| Kontrol | Sonuç |
|---|---|
| G1: elek = deneme bölmesi (n ≤ 10⁴) | geçti |
| G2: sentetik x^{5/4}cos(7,067 log x) sinyali boru hattından geçince tepe | 7,077, geçti |
| A1: S(10⁷) / (C·10¹⁴/2) − 1 | 5,0·10⁻⁶ < 10⁻³, geçti (C = 0,704442) |
| **A2:** [2, 20] aralığındaki en büyük tepe γ₁/2 = 7,067 ± 0,5 içinde mi | **7,077, geçti** |
| **A3 kontrol:** 1000'lik bloklarda karıştırılmış rad tepeyi kaybetmeli | **kaybetmedi (6,907): kontrol işlevi görmedi** |

**Betimsel:** Ana sinyalin ilk beş tepesi ile γ_k/2 değerleri:

| Tepe (göreli yükseklik) | En yakın γ_k/2 |
|---|---|
| 7,077 (1,00) | γ₁/2 = 7,067 |
| 10,531 (0,82) | γ₂/2 = 10,511 |
| 16,414 (0,61) | γ₅/2 = 16,468 |
| 18,802 (0,49) | — (γ₆/2 ≈ 18,79; önkayıtta listelenmemişti) |
| 12,449 (0,37) | γ₃/2 = 12,505 |

γ₄/2 = 15,21 ilk beşte yok. γ₆ ≈ 37,586 bilinen bir değer; ama önkayıtta yalnız k = 1…5 yazılmıştı, bu eşleşme sonradan.

### A3 neden işlemedi

Kontrolü ben yanlış kurdum. Bir blok içinde karıştırma, her blok sınırında kümülatif toplamı **tam olarak** korur: x 1000'in katı olduğunda S₂(x) = S(x). x ≥ 10³ örneklerinde fark yalnızca son yarım bloktan gelir ve x büyüdükçe x^{5/4}'e göre küçülür. Kontrol sinyali silemedi, çünkü sinyalin neredeyse tamamını taşıyordu. Bu, sonucun sahte olduğunu göstermez; ama protokole göre **A2'nin sonucu kontrolle desteklenmiş değil**.

Doğru bir kontrol (örneğin aynı yerel ortalamaya sahip rastgele çarpımsal bir fonksiyon, ya da sinyali gerçekten bozan bir karıştırma) yeni bir önkayıt ister. Bulunan tepelerin dört ayrı γ_k/2'ye 0,06 içinde oturması güçlü bir işaret [H], ama önkayıtlı kanıt değil.

## KS-14b — Mason–Stothers çarpım tablosu eleğiyle

[Protokol](../../audit/ks14b-protocol-2026-12-11.md). İndirgenemez polinomlar bir polinom çarpım tablosu eleğiyle bulundu: tabloda daha küçük iki polinomun çarpımı olarak işaretlenmeyen monik polinom indirgenemezdir.

| Kontrol | 𝔽₂, derece ≤ 10 | 𝔽₃, derece ≤ 6 |
|---|---|---|
| G1: indirgenemez sayısı = Gauss formülü (her derecede) | geçti (226) | geçti (196) |
| G2: her çarpanlara ayırma geri çarpılınca polinomu veriyor | geçti | geçti |
| **B1:** türevi sıfır olmayan üçlülerde max deg ≤ deg rad − 1 ihlali | **0 / 1.047.552** | **0 / 1.594.080** |
| B2 kontrol: hepsi p'inci kuvvet olan üçlülerde ihlal olmalı | 450 / 1023 ihlal | 240 / 240 ihlal |
| B3: q_F = max deg / deg rad < 1 | en büyük 0,909 (10/11) | en büyük 0,857 (6/7) |

**Betimsel:** Sınırın eşitlikle sağlandığı (max deg = deg rad − 1) üçlülerin payı 𝔽₂'de %0,015, 𝔽₃'te %0,050. ℤ tarafında, c ≤ 10⁴ için 15.198.742 aralarında asal üçlünün 121'inde q > 1, yani c > rad(abc) (pay 8,0·10⁻⁶).

## Ne gösteriyor, ne göstermiyor

- [K] Eğri tarafında abc'nin sınırı **sabitsiz ve istisnasız**: 2,6 milyon üçlüde tek ihlal yok. Kalite hiçbir zaman 1'e ulaşmıyor. İhlaller yalnızca türevin sıfır olduğu yerde çıkıyor: hepsi p'inci kuvvet olan üçlülerde. Türev, ispatın taşıyıcısı; kontrol de tam onun yokluğunda kırılıyor.
- [K] ℤ tarafında aynı ölçü 1'i aşabiliyor (121 üçlü). abc bunu yasaklamıyor; yalnızca q'nun 1 + ε'u aşmasını sonlu sayıda üçlüyle sınırlıyor. İki taraf arasındaki fark, sınırın sabitinde ve ε'unda.
- [K] Radikal toplamı ortalamada C x²/2'ye çok iyi oturuyor (10⁷'de 5·10⁻⁶ göreli hata). Bu ortalama bireysel üçlüler hakkında bir şey söylemiyor; §1'deki rank 1 dersi.
- [H] E(x)'in spektrumu zeta sıfırlarının yarısında tepeler gösteriyor. Radikaller, ortalamada, asallarla aynı spektrumu taşıyor olabilir. Kontrol işlemediği için bu önkayıtlı bir sonuç değil.
- RH, ℤ'deki abc ya da Alpöge duyurusu hakkında hiçbir şey söylemiyor.

## Önceki literatür

*Web taraması, 2026-12-11. Çoğu kaynağın yalnızca özeti ya da ikincil anlatımı okundu; tam metinler okunmadı.*

- **Σ rad(n) ~ C x²/2, C = ∏(1 − 1/(p(p+1))):** Aynı sabit ve O(x^{3/2} log x) hata terimiyle bir türetme çevrimiçi bir notta bulundu ([zwurc, 2015](https://zwurc.blogspot.com/2015/04/number-theory-average-order-of.html)). Bu taramada hakemli bir kaynak bulunamadı; sonuç standart Dirichlet serisi yöntemiyle çıkıyor. [Radical of an integer](https://en.wikipedia.org/wiki/Radical_of_an_integer)
- **γ/2 tepeleri:** Karesiz sayıların sayım fonksiyonunda hata terimi ζ(s)/ζ(2s) üzerinden ζ(2s)'nin sıfırlarına, yani s = ρ/2'ye bağlanır ([Gorodetsky–Matomäki–Radziwiłł–Rodgers, arXiv 2006.04060](https://arxiv.org/pdf/2006.04060)). KS-14a'daki türetme (G(s) = H(s)/ζ(2s−2), kutuplar s = 1 + ρ/2'de) bu bilinen mekanizmanın radikal karşılığı. Radikal toplamının spektrumunu doğrudan inceleyen bir kaynak bu taramada bulunamadı.
- **Mason–Stothers:** İlk ispat Stothers (1981, *Quart. J. Math. Oxford*). Mason bağımsız olarak daha genel biçimde buldu (1983–84). Snyder kısa ve elementer bir ispat verdi (2000). Wronskian ispatında abc/rad(abc), Wronskian'ı böler; ana uygulaması polinomlar için Fermat. [Lean 4 biçimselleştirmesi, arXiv 2408.15180](https://arxiv.org/pdf/2408.15180) · [MathWorld](https://mathworld.wolfram.com/MasonsTheorem.html)
- **Bu deneyin yeri:** İki sonuç da biliniyor ya da bilinen bir mekanizmanın doğrudan karşılığı. KS-14b bilinen bir teoremin sonlu yeniden sayımı.

Kayıt: KS-14a protokol `cd4fec9eec9b`, betik `73862c41ab36`, 2026-12-11T19:24:12 UTC · KS-14b protokol `1c1fef438f3a`, betik `8fa15ef315a6`, 2026-12-11T19:24:58 UTC.
[Kod 14a](../../code/tohum14a_radikal_toplam_spektrum.py) · [Sonuç 14a](../../audit/ks14a-results/results.json) · [Kod 14b](../../code/tohum14b_mason_stothers.py) · [Sonuç 14b](../../audit/ks14b-results/results.json)

## KS-14c — kontrolün düzgün tekrarı (2026-12-11)

[Protokol](../../audit/ks14c-protocol-2026-12-11.md) · [Kod](../../code/tohum14c_radikal_spektrum_kontrol.py) · [Sonuç](../../audit/ks14c-results/results.json)

**Neyin ileriye dönük olduğu:** 10⁷'e kadarki spektrum KS-14a'da görülmüştü. Sıfır karşılaştırması ve 10⁸'e kadar genişletilmiş penceredeki bütün sonuçlar görülmemişti.

İstatistik T: en büyük beş tepeden kaçının bir γ_k/2 değerine (k ≤ 10) ±0,15 içinde düştüğü. Sıfır modeli: rad(n)/n oranları [1, 10⁷] boyunca rastgele karıştırılıp n ile çarpılıyor. Bu, ortalamayı ve x² büyümesini koruyor, aritmetiği siliyor.

| Kontrol | Sonuç |
|---|---|
| G1: int32 elek = deneme bölmesi (n ≤ 10⁴ ve 10⁸'e kadar 1000 rastgele n) | geçti |
| G2: KS-14a'nın ana sonucu yeniden üretiliyor (7,077) | geçti |
| **P1 (yeni veri):** [10³, 10⁸] penceresinde T ≥ 4 | **T = 5, geçti** |
| **P2 (kontrol):** sıfır kopyalarında T_sur ≥ T_gözlenen payı ≤ %1 | **0/200, geçti** |

10⁸ penceresindeki tepeler ve hedefler:

| Tepe | γ_k/2 | Fark |
|---|---|---|
| 7,0602 | γ₁/2 = 7,0674 | 0,007 |
| 10,5051 | γ₂/2 = 10,5110 | 0,006 |
| 16,4738 | γ₅/2 = 16,4675 | 0,006 |
| 18,7931 | γ₆/2 = 18,7931 | 0,000 |
| 12,4833 | γ₃/2 = 12,5054 | 0,022 |

Sıfır kopyalarında T'nin dağılımı: 0 → 134, 1 → 59, 2 → 6, 3 → 1; 4 ve 5 hiç yok.

**Okuma.** KS-14a'nın [H] düzeyindeki sonucu bu protokolle [K]'ya çıkıyor (sayısal, sonlu aralık): Σ rad(n)'nin hata terimi, zeta sıfırlarını γ/2 frekanslarında taşıyor. Tepeler daha uzun pencerede hedeflere yaklaştı; bu, çözünürlük arttıkça beklenen davranış. γ₄/2 = 15,21 ilk beşte yine yok; bunun genliğinin küçük olmasından mı geldiği incelenmedi.

**Kırılma noktası (önceden yazıldı).** Sıfır modelinin dalgalanmaları x^{3/2} gibi büyüyor, sinyalden (x^{5/4}) büyük. Yani sınanan şey "aritmetiksiz dalgalanmalar γ/2 ile hizalanmaz"; varyansı eşlenmiş bir alternatif değil. ±0,15 penceresi ve k ≤ 10, KS-14a'nın tepe aralıkları görüldükten sonra seçildi. Mekanizma (ζ(2s−2)'nin sıfırları) karesiz sayılarda bilinen mekanizmanın karşılığı; RH sınanmadı.
