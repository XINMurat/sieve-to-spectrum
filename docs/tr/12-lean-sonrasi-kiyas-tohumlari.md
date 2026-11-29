# Lean sonrası Kıyas: yeni deney tohumları

> **Güncel durum (29 Kasım):** KS-05–08 çalıştırıldı; sonuçlar 13–16 yazılarında. Aşağıdaki [S] ve “çalıştırılmadı” ifadeleri özgün tohum üretim kaydıdır.

2026-11-29 · [S] Spekülatif / Speculative. Deneyler çalıştırılmadı.

> [English](../en/12-post-lean-kiyas-seeds.md)

Amaç: yeni açıklamaları sınanabilir öğrenme görevlerine çevirmek. Dört operatör kullanıldı; önceki Tohum 1–4 korunuyor. Yeni kimlikler KS-05–08. Dış literatür taranmadığı için hepsi [S]; Mizan önkaydına aktarım bekliyor. Yerel kaynak incelemesi bir literatür taraması sayılmadı.

Makine kaydı (Türkçe alan değerleri): [YAML](../kiyas-seeds-2026-11-29.yaml).

## KS-05 — Ramp/Mellin aktarımı `[S]`

- **Operator:** O7
- **İddia:** Λχ katsayılarını aynı sonlu toplamda koruyup dönüşüm aracını değiştirmek, doğrudan toplam ile Mellin hesabını bağlayabilir.
- **Illet:** Sonlu toplama doğrusallık uygulanır; her rampanın dönüşümü aynı n^(−s)/(s(s−1)) çekirdeğidir.
- **Kırılma noktası:** Sonsuz kuyruk, Re s≤1, aşikâr karakter düzeltmeleri ve n=0 ayrı ele alınmazsa aktarım geçersizdir.
- **En ucuz çürütme/kontrol:** Önce n=1,2,4 tek rampaları; sonra modül 1 ve modül 5 karakterleri için n≤32. s=2 ve 2+i. İntegrali kırılma noktalarında böl; doğrudan sonlu formülle karşılaştır. Λ yerine log n ve χ yerine χ² koyulan bozuk kontrolleri ayırt et. Tüm bozuk kontrollerin her noktada ayrılması beklenmez.
- **Prior art:** MellinRamp.lean (yerel yayın 2026); Tohum 3 (2026). Klasik Mellin dönüşümü ve von Mangoldt/logaritmik türev literatürü dış kaynaklardan taranmadı.

## KS-06 — Frekans ile büyümeyi ayırmak `[S]`

- **Operator:** O6
- **İddia:** Aynı frekanslı sentetik sinyallerin β büyüme üssü, tepe konumundan ayrı bir ölçümle ayırt edilebilir.
- **Illet:** Log koordinatında x^β cos(γ log x)=exp(βu)cos(γu): taşıyıcı frekansı ile zarf farklı parametrelerdir.
- **Kırılma noktası:** Birçok frekans, iptal, kısa pencere ve gürültü zarf tahminini bozabilir; sentetik başarı gerçek asal veriye taşınmaz.
- **En ucuz çürütme/kontrol:** β=0.3,0.5,0.7; γ=14,21; u∈[2,8],[8,14], her pencerede aynı 2048 örnek. Önce gürültüsüz, sonra sabit tohumlu gürültü. FFT tepe konumu ve bağımsız zarf eğimini ölç; aynı bütçeli tam sinyal uyumunu referans al. β bilgisini ölçüme verme.
- **Prior art:** s07_theta_korlugu.py (2026); klasik genlik modülasyonu ve üstel sinyal kestirimi, dış literatür taranmadı.

## KS-07 — Pozitiflik kaldırılınca iptal `[S]`

- **Operator:** O3
- **İddia:** Pozitif ağırlık koşulu kaldırılırsa aynı karakterin iki kopyası toplamda tamamen iptal olabilir; toplam tek başına bileşeni belirleyemez.
- **Illet:** Gm karakter katkılarında doğrusaldır; aynı nesnenin +a ve −a katsayıları birbirini siler.
- **Kırılma noktası:** İşaretli aile gerçek CharFamily.a_pos koşulunu ihlal eder. Bu, pozitif ailede iptal veya RH karşıörneği değildir.
- **En ucuz çürütme/kontrol:** Tek sembolik G ve tek sembolik kutup c/(s−ρ) üzerinde (1,1) ile (1,−1) ağırlıklarını karşılaştır; c≠0 dalını ayır. Ardından aynı sayıda terimli farklı-kutup kontrolü ekle: karşıt ağırlıklar farklı kutupları özdeş olarak silemez.
- **Prior art:** CharFamily.lean (2026); P01/P06 okuma yolu (2026); klasik logaritmik türev rezidüsü literatürü dış kaynaklardan taranmadı.

## KS-08 — İyi pencerelerin dışında körlük `[S]`

- **Operator:** O2
- **İddia:** Sadece iyi pencereleri ölçen bir araç, o pencerelerde özdeş fakat aralarda farklı büyüyen iki fonksiyonu ayıramaz.
- **Illet:** Kısıtlama haritası küresel fonksiyondan gözlenen alt kümeye gider; dışarıdaki farkları çekirdeğinde kaybeder.
- **Kırılma noktası:** Keyfi fonksiyonlar L-fonksiyonu/Mellin/Landau koşullarını sağlamaz. Bu kontrol pencere ölçütünü çürütmez.
- **En ucuz çürütme/kontrol:** Y_n=2^(3^n), λ=2 seç; W=∪[Y_n,Y_n²]. f=0 ve g, W içinde 0 dışında x olsun. İlk üç pencere ve aralarından noktalar seç; içeride eşitlik ve dışarıda ayrımı sembolik doğrula. Sonlu örnekleme ile sonsuz nicemi ispatladığını söyleme; formülün ayrı cebirsel gerekçesini yaz.
- **Prior art:** WindowHypOfRpow.lean ve MATEMATIKSEL-GECIS.md (2026); klasik kısmi gözlem/özdeşlenebilirlik literatürü dış kaynaklardan taranmadı.

## Ortak ölçüm sözleşmesi

Hakem planı: runtime; deterministik betikler henüz yazılmadı. Aracı bilinen pozitif/negatif örneklerle doğrulamadan sonuç yorumlanmaz. Yeni model kapasitesi eklenmez; kıyas kolları aynı örnek/terim bütçesini kullanır. Sayısal toleranslar önce ayrı kalibrasyonda belirlenip Mizan önkaydında kilitlenecek; bu belgede sonuçlara bakılarak eşik seçilmedi. Sembolik kontrollerde tam eşitlik aranır. Hatalı kontrol ayrışmıyorsa önce ölçüm aracı/senaryo düzeltilir; bu tek başına matematiğin çürütülmesi değildir.

Beklenti: klasik yapısal kontrollerin çalışması; gerçek asal kalana aktarım açık. Önceki dört deneyin üçü negatif, biri iç tutarlılık bakımından pozitifti; bu oran yeni sentetik deneylerin başarı olasılığı değildir. 03 yazısındaki yaklaşık 9/9 özgünlük reddi tarihsel öz bildirimdir, yeniden denetlenmedi. Özgünlük ve üstünlük iddiası yoktur. Emek tahmini küçük kontrol betikleridir; maliyet ölçülmedi.

## Bütün çiftlerin kontrolü

| A | B | Relation |
|---|---|---|
| KS-05 | KS-06 | independent |
| KS-05 | KS-07 | shared_illet |
| KS-05 | KS-08 | independent |
| KS-06 | KS-07 | independent |
| KS-06 | KS-08 | independent |
| KS-07 | KS-08 | independent |

Dört tohum, üç ihtiyatlı yapısal grup: KS-05/07 doğrusallığı paylaşır; KS-06 parametre ayrımını, KS-08 kısmi gözlemi sınar. Bu istatistiksel bağımsızlık değildir. Hiçbiri diğerinin deney sonucunu gerektirmez.

## Elenen fikirler

- Ga=Gm=shaLen: ad/tip yakınlığı eşitlik değildir.
- Küçük (q,d) çiftinden VWin: analitik ve ölçek koşulları eksik.
- FFT tepesinden RH: büyüme ve sonsuz nicem bilgisi eksik.

Sıra: KS-05 → KS-06; KS-07/08 karşı kontrolleri ayrı çalışılabilir. Kıyas paketinde belgelenen kiyas_validate.py bu kurulumda bulunamadı. YAML ayrıştırması ve alan/çift kapsamı yerel kontrollerle denetlendi; resmî Kıyas doğrulayıcısı geçti denmiyor. Yapı kontrolü fikirlerin doğruluğunu göstermez.

## KS-05 çalışma sonucu — 29 Kasım 2026

Yukarıdaki “çalıştırılmadı” ifadeleri tasarım anını kaydeder. [Sonuç raporu](13-deney-tohum5-ramp-mellin.md) — Sonlu ramp/Mellin kontrolleri geçti; KS-06–08 bekliyor. RH veya Lean doğrulaması yapılmadı.

## KS-06 — 29 Kasım 2026

[Sonuç raporu](14-deney-tohum6-frekans-buyume.md) — 48 sentetik örnek ve 16 grup kontrolü geçti. Önceki bekliyor kayıtları tarihseldir; KS-07/08 hâlâ bekliyor.

## KS-07 — 2026-11-29

[Sonuç raporu](15-deney-tohum7-pozitiflik-iptal.md) — 14/14 sembolik kontrol geçti. Pozitif ağırlık tek başına yeterli değil; rezidü yapısı da gerekli. Önceki bekliyor kayıtları tarihseldir; KS-08 bekliyor.

## KS-08 ve seri kapanışı — 2026-11-29

[Sonuç ve dört deneyin özeti](16-deney-tohum8-pencere-korlugu.md) — 18/18 kontrol geçti. KS-05–08 tamamlandı; önceki bekliyor ifadeleri tarihsel kayıt. Sonuçlar sonlu/sentetik/sembolik kapsamda, RH veya Lean doğrulaması değil.


## Kısa ispattan sonra: KS-09–11

2026-11-29 · [S] Spekülatif. Deneyler çalıştırılmadı. Kaynak: iki sürümün ortak altı fikri ([11. yazının eki](11-alpoge-ispati-ve-merdiven.md#kısa-ispattan-sonra--29-kasım-2026)).
Makine kaydı: [YAML](../kiyas-seeds-2026-11-29-ks09-11.yaml). Dış literatür taranmadı; aşağıdaki klasik adlar belge dışı bilgidir.

### KS-09 — Chebyshev ilkesi: bölünebilirlikten üst sınır `[S]`

- **Operator:** O7
- **Fikir:** 4 (boyut ile bölünebilirlik), en küçük örneği.
- **İddia:** Çok asala bölünen ama büyük olmayan bir tamsayı, o asallar üzerindeki toplamı yukarıdan sınırlar. Merkezî binom katsayısı
  C(2n, n), (n, 2n] aralığındaki her asalla bölünür ve 4^n'den küçüktür; buradan θ(2n) − θ(n) < 2n log 2 çıkar.
- **Illet:** Bölünebilirlik log'da toplam verir (Σ log p ≤ log C(2n, n)); boyut log'da üst sınır verir (log C(2n, n) < 2n log 2). İki yönün çatışması toplamı sınırlar.
- **Kırılma noktası:** Bu üst sınırdır; asal sayı teoremini ya da RH tipi bir hata terimini vermez. Bölünebilirlik bir asal kuvvetinde değil, yalnız ilk kuvvette kullanılır.
- **En ucuz çürütme/kontrol:** n ≤ 10⁵ için Π_{n<p≤2n} p | C(2n, n) bölünebilirliğini ve θ(2n) − θ(n) < 2n log 2 eşitsizliğini tam sayılarla denetle. Bozuk kontroller: (n, 2n] yerine (n/2, n] (bölünebilirlik bozulmalı); 4^n yerine 3^n (sınır bir yerde aşılmalı).
- **Prior art (belge dışı):** Chebyshev 1852; Erdős'ün Bertrand ispatı. Kısa sürümün literatür bölümü Pritsker 2005'i (Gelfond–Schnirelman yöntemi) anıyor [K].

### KS-10 — Stepanov yöntemi, oyuncak ölçekte `[S]`

- **Operator:** O6
- **Fikir:** 3 ve 4 (zorunlu bölünebilirlik + boyut), sonlu cisimde.
- **İddia:** 𝔽_p üzerinde y² = f(x) eğrisinin noktalarında yüksek mertebeden sıfırı olan, derecesi sınırlı bir yardımcı polinom, nokta sayısına
  p + O(√p) türünden bir üst sınır verir.
- **Illet:** Her noktada ℓ mertebeli sıfır, toplam sıfır sayısını ℓ·N yapar; polinomun derecesi D ise ℓ·N ≤ D. Derece ve mertebe parametreleri p'ye göre ayarlanınca sınır √p mertebesine iner.
- **Kırılma noktası:** Yardımcı polinomun var olduğunu göstermek doğrusal cebir boyut sayımı ister; küçük p'de sabitler baskın olabilir. Bu oyuncak RH'nin ℚ'daki biçimini sınamaz.
- **En ucuz çürütme/kontrol:** Önce p ≤ 200 için birkaç eliptik eğride N'yi say ve |N − (p + 1)| ≤ 2√p'yi (Hasse) denetle. Sonra küçük p ve sabit ℓ, D için koşulların doğrusal sistemini kur, sıfırdan farklı çözümün varlığını ve sıfır sayısı sınırını tam aritmetikle doğrula. Bozuk kontrol: mertebe koşulunu düşür, sınırın p'ye kaydığını gör.
- **Prior art (belge dışı):** Stepanov 1969; Bombieri 1973 (kısa sürümün atıfı [K]); Schmidt'in ders notları.

### KS-11 — Kazanç ve maliyet dengesi: neden ½ `[S]`

- **Operator:** O3
- **Fikir:** 5 (yineleme ve ½ üssü).
- **İddia:** Kazancı m ile doğrusal, maliyeti m^k ile büyüyen bir hata modelinde en iyi m ve elde edilen üs k'ye bağlıdır. Model R(m) = (α m^k + β x) / (m x)
  için m* ∝ x^(1/k) ve R* ∝ x^(−1/k); k = 2'de m* ∝ √x ve R* ∝ x^(−1/2).
- **Illet:** Bölmedeki m doğrusal kazançtır; payda m^k biriken maliyet, β x yineleme olmadan kalan hata. Türev sıfırı en iyi dengeyi verir.
- **Kırılma noktası:** Bu bir karikatürdür. Kısa sürümde m ∈ [√x, 2√x] ve R ≤ φ(q₀) log⁶ b / m + … [K]; gerçek hata terimleri, ölçekler ve sabitler modelde yok. Model yalnız "½ nereden gelebilir" sorusuna yön verir.
- **En ucuz çürütme/kontrol:** k = 2, 3 ve x = 10³…10⁹ için m*'ı sayısal olarak bul; log R*'ın log x'e eğimini ölç ve −1/k ile karşılaştır. Bozuk kontrol: kazancı √m yap (m yerine) ve eğimin değiştiğini gör.
- **Prior art:** Rubinstein'ın kısa ispat özeti, Adım 10 ("gain linear in m, costs quadratic") [K, dış kaynak]; klasik optimizasyon.

### Çift kontrolü

| A | B | İlişki |
|---|---|---|
| KS-09 | KS-10 | shared_illet (bölünebilirlik ↔ boyut çatışması) |
| KS-09 | KS-11 | independent |
| KS-10 | KS-11 | independent |

İki bağımsız grup: KS-09/10 aynı ilkeyi iki ortamda (tamsayılar, sonlu cisim) sınar; KS-11 parametre dengesini. Sıra önerisi: KS-09 → KS-11 → KS-10 (en pahalısı).

## KS-09–12 — 29 Kasım 2026

KS-09–11 ve 11. yazının bekleyen önerisi KS-12 koşuldu: [KS-09](17-deney-tohum9-chebyshev-ilkesi.md) 5/5, [KS-10](18-deney-tohum10-stepanov-parcalari.md) dört parçanın dördü (yöntemin kendisi açık), [KS-11](19-deney-tohum11-kazanc-maliyet.md) 4/4, [KS-12](20-deney-tohum12-yardimci-asallar.md) 5/5. Yukarıdaki "çalıştırılmadı" ifadeleri tasarım anının kaydıdır.
