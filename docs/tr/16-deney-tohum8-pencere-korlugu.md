# Deney — KS-08: iyi pencerelerin dışındaki körlük

2026-11-29 · **18/18 tam kontrol geçti. KS-05–08 serisi tamamlandı.**

> [English](../en/16-experiment-seed8-window-blindness.md)

[K] Sonlu kontroller tam tamsayı/rasyonel hesap ve sembolik sadeleştirmeyle çalıştırıldı. Sonsuz aile hakkındaki sonuç aşağıda ayrıca cebirsel olarak gerekçelendiriliyor; 18 örnekten genellenmiyor. Bu sentetik fonksiyon örneği gerçek L-fonksiyonları, Landau veya RH için karşıörnek değildir. Yeni matematik ve dış literatür taraması iddiası yoktur; tarihsel Kıyas [S] kaydı korunur.

## Ön kayıt ve nesneler

[Protokol](../../audit/ks08-protocol-2026-11-29.md), çalıştırmadan önce yazıldı. n≥1 ve x>0 için:

    Y_n = 2^(3^n)
    W = birleşim_n [Y_n, Y_n²]  (kapalı aralıklar)
    f(x) = 0
    g(x) = 0, x∈W ise; x, aksi halde.

Ölçüm yalnız W'ye kısıtlanırsa f ve g ayırt edilemez: ikisi de sıfırdır. Aralıkların dışında farklıdırlar.

## Sonlu kontroller

| Kontrol | Sonuç |
|---|---|
| İlk üç pencerenin sol uç, orta ve sağ uçları | 9/9: doğru pencere bulundu, f=g=0 |
| X_n=2Y_n², n=1,2,3 | 3/3: aralık boşluğunda; g−f=X_n>0 |
| Y_(n+1)=Y_n³>Y_n² | 3/3 tam tamsayı kontrolü |
| Dördüncü pencere başlangıcı Y₄ | Sonsuz-aile araması üyeliği buldu; üç pencerelik kesim kaçırdı |
| X=2Y² için X/√X | √2·Y, Y>0 altında tam eşitlik |
| İyi pencerede sıfır majorantın ağırlıklı integrali | [8,64] üzerinde tam sıfır |

Somut ilk pencere [8,64]; içeride x=36 için f=g=0. Sonraki pencere 512'de başlar; aradaki x=128 için f=0, g=128. İkinci ve üçüncü boşluk kontrolleri sırasıyla x=524288 ve x=36028797018963968 değerlerini kullandı; büyük sayılar kayan noktaya dönüştürülmedi.

Üyelik araması sabit üç pencereye kesilmez: y=8'den başlayıp y←y³ ile, x aralığa girene veya sonraki sol uç x'i aşana kadar ilerler. Her sabit sonlu x için biter. Bu yöntem sonsuz listeyi depolamaz; dördüncü pencere kontrolü erken kesme hatasını özellikle sınar.

## Aracın karşı kontrolleri

Hedeflerden önce bilinen içeride x=16 ve dışarıda x=128 kontrolleri geçti. Kapalı aralık yerine kasıtlı açık aralık kullanımı altı uç noktanın altısında yakalandı. Kasıtlı yanlış g=x uygulaması dokuz içeride örneğin dokuzunda ayrıldı. Hata toleransı veya sonuç sonrası eşik değişimi yoktur.

## Sonsuz aile için ayrı cebirsel gerekçe

1. Y_n→∞ ve Y_(n+1)=Y_n³. Y_n≥8 olduğundan Y_n²<Y_n³; pencereler arasında boşluk kalır.
2. Her Y₀ için Y_n≥Y₀ olacak bir n bulunur. O pencerenin her noktasında f=g=0. Dolayısıyla keyfi ileride iyi pencereler gerçekten vardır.
3. X_n=2Y_n² için Y_n²<X_n<Y_n³=Y_(n+1), çünkü Y_n>2. Bu yüzden X_n∉W ve g(X_n)=X_n.
4. Her sabit θ<1 için g(X_n)/X_n^θ=X_n^(1−θ)→∞. Bu nedenle hiçbir sabit C>0 için g(x)≤Cx^θ bütün yeterince büyük x'lerde geçerli olamaz. f ise bu sınırı sağlar.

Aynı pencere gözlemi, farklı küresel davranışla uyumludur. Örneğin θ=1/2 için boşluklardaki oran √2·Y_n'dir ve sınırsız büyür. Buradaki sonsuzluk sonucu hesap tablosundan değil, açık diziler ve üs eşitsizliklerinden gelir; Lean ile biçimselleştirilmedi.

## Lean okumasına etkisi

“Her Y₀ için ileride bir iyi pencere” ile “bir X₀'dan sonra her x iyi” nicemleri birbirinin yerine konamaz. Bu sentetik model, yalnız pencere gözleminden küresel kuvvet sınırı çıkarmayı engeller.

Bu, Lean'deki sıfırsızlık kriterini çürütmez: keyfi g'nin bir karakter ailesinden gelen Gm olduğu, uygun Mellin/logaritmik türev ilişkisini ve diğer analitik koşulları sağladığı gösterilmedi. Sıfır majorant iyi pencerelerde yeterli olabilir; bu tek başına g'yi kriterin bütün girdilerini sağlayan nesne yapmaz. Süreksizlikler de gerçek analitik nesneyle özdeşlik kurulmadığının açık hatırlatıcısıdır.

## Dört deneyin kapanışı

| Deney | Gözlenen sonuç | Çıkarılamayan sonuç |
|---|---|---|
| KS-05 | Sonlu ramp/Mellin hesabı ve kontrolleri geçti | Sonsuz seri kesme hatası yoktur; RH doğrudur |
| KS-06 | 48 sentetik örnekte frekans ve büyüme ayrı ölçüldü | Gerçek asal kalanın büyüme sınırı kanıtlandı |
| KS-07 | 14 sembolik kontrol; iptal ve rezidü koşulları ayrıldı | Pozitif ağırlıklar tek başına bütün iptalleri önler |
| KS-08 | 18 kontrol ve ayrı cebirsel gerekçe; pencere/küresel ayrımı | Landau kriteri yanlıştır |

Bu dört başarı, dört açık matematik probleminin çözümü değildir; klasik mekanizmaları ve yanlış aktarım risklerini kontrol eden öğretici örneklerin başarısıdır. Kıyas'ın serbest fikir üretimine üstünlüğü veya insan öğrenme etkisi ölçülmedi. Tarihsel önkayıtlar ve [S] tohumlar değiştirilmedi; sonuçlar ayrı kayıtlarla bağlandı.

Sonraki araştırma seçeneği: gerçek kaynakta Gm → Mellin/logaritmik türev → poleData/Landau yolunu koşullarıyla eşlemek. Bu, tamamlanan deneylerin otomatik devamı veya burada yapılmış bir doğrulama değildir.

## Kayıtlar ve tekrar çalışma

- [Kod](../../code/tohum8_pencere_korlugu.py)
- [18 kontrol, araç kontrolleri ve hash'ler](../../audit/ks08-results/results.json)

SymPy 1.14.0; UTC zamanı ham kayıtta. Kod/protokol hash'leri tekrar kontrol edildi. Ayrı çalışma kopyasında sonuç dosyası yokken:

```powershell
python code/tohum8_pencere_korlugu.py
```

Betik mevcut kaydı ezmez. Tam test listesi protokolde, tüm çıktılar JSON dosyasındadır.
