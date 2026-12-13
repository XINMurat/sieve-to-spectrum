# Alpöge'nin Lean İspatı ve Lif Merdiveni

*Kasım 2026'da yayımlanan, Lean 4'te biçimselleştirilmiş RH/GRH iddiasının
merdivenin hangi basamağına düştüğünün haritası.*

> 🌐 **Dil / Language:** **Türkçe** · [English](../en/11-alpoge-proof-and-the-ladder.md)

---

> **29 Kasım güncellemesi:** Aşağıdaki ilk harita tarihsel okumadır. Güncel düzeltmeler, kaynak izi ve deney önerileri yazının sonundaki güncellemededir.

## Bu yazı hakkında

20 Kasım 2026'da Levent Alpöge, Riemann Hipotezi'nin ve Dirichlet
L-fonksiyonları için Genelleştirilmiş Riemann Hipotezi'nin bir ispatını
**yalnızca Lean 4 kodu olarak** yayımladı: 175.187 dosya, yaklaşık 17,5
milyon satır, insan diliyle yazılmış bir makale yok. Bu yazı o kodun merdivenle
ilişkisini kuruyor.

**Bu bir ispat değerlendirmesi değildir.** İspatın doğru olup olmadığı
konusunda burada hiçbir şey söylenmiyor. Yazıldığı tarihte (26 Kasım 2026)
tam derleme ve `#print axioms` henüz yapılmamıştı; bağımsız bir uzman
incelemesi yoktu.

Kaynaklar ve yöntem:

- Kod: `tamnd/riemann-lean` aynası (yayınla dosya dosya özdeş olduğu
  doğrulanmış; ayna sahibinin beyanı).
- Yapı: [Röntgen](https://github.com/XINMurat/rontgen) ile metin düzeyinde
  tarama (derleme gerektirmez): import grafiği, bildirim iskeleti, güven
  envanteri.
- Anlatım: topluluk sitesi riemann.tamnd.com'un 11 bölümünden 5'i
  (trunk, galois-row, vwin, weil-bound, theta-matching) ve güven sayfası.
  Bu anlatımı yazar değil ayna sahibi yazmıştır ve kendisi de denetlenmemiştir.

Kanıt katmanları denetim dosyasındaki gibi: **[K]** ölçüldü/okundu,
**[H]** makul hipotez, **[S]** spekülatif.

---

## Ne kanıtlandığı iddia ediliyor [K]

`Statements.lean` dört ifadeyi Mathlib'in `DirichletCharacter.LFunction`
tanımı üzerine kuruyor; beşincisi Mathlib'in kendi `RiemannHypothesis`
tanımı:

| Lean adı | İçerik |
|---|---|
| `riemannHypothesis` | ζ'nin aşikâr olmayan sıfırları Re s = ½ üzerinde |
| `LFunction_ne_zero_of_half_lt_re` | her χ için L(s, χ) ≠ 0, Re s > ½ |
| `LFunction_eq_zero_re` | kritik şeritteki her sıfır Re s = ½ üzerinde |
| `LFunction_eq_zero_re_of_isPrimitive` | aynısı, ilkel karakterler |

Bu, **Tohum 3'ün nesnesidir** (`05-deney-tohum3-dirichlet-karakterleri.md`):
Möbius yapısının Dirichlet karakterlerine taşındığı aile. Nesne aynı;
yöntem bambaşka.

---

## Ana hat: ispat merdivenin neresinde duruyor

Topluluk anlatımına göre zincir şöyle iniyor [H — anlatım denetlenmedi]:

1. RH ← ζ'nin Re s > ½'de sıfırsızlığı (klasik adım, yalnız Mathlib).
2. ← **EveryCharacter**: bütün Dirichlet karakterleri için GRH.
   İlkel olmayanlar Euler çarpanlarıyla, ilkeller ayrı bir yoldan.
3. ← **Galois satırı (Row0b)**: CM cisimler üzerinde GL_a'nın cuspidal
   temsillerine ℓ-adik Galois temsilleri, yerel Langlands ile uyumlu.
4. Destekler: unitary gruplar arası **theta yükseltmeleri** (Siegel–Weil),
   siklotomik cisimlerde Tate–Shafarevich uzunlukları için bir **pencere
   sınırı** (VWin), Shimura kuleleri üzerinde **aritmetik pozitiflik**
   (WeilBound), Landau tipi bir sıfırsız bölge ölçütü.

Kod bunu doğruluyor [K]: `Main` → `Supplements.Kernels.MainTheoremsAll` →
… → `Development.AutomorphicArithmetic.CharacterBoxes.MainConclusion` →
`RiemannHypothesisOfEveryCharacter`.

**Merdivene göre:** ispat tamamen **7. basamakta** (Langlands, otomorfik
temsiller, Galois temsilleri) duruyor ve 4. basamağa (sıfırlar) oradan
iniyor. 1–3, 5 ve 6. basamaklar yolda görünmüyor.

---

## Basamak basamak karşılaştırma

| Basamak | Merdivendeki nesne | İspatta | Katman |
|---|---|---|---|
| 1 | d(n), çarpım tablosu, elek | Yok. Yollardaki "Sieve" eşleşmeleri `Cosieves` (kategori kuramı) | [K] |
| 2 | faz, eşdağılım | Görünmüyor | [H] |
| 3 | GUE, Montgomery | Yok. Yollardaki "GUE" harf dizisi tesadüfi | [K] |
| 4 | sıfırlar, açık formül | Hedef. Açık formülün kendisi değil, Guinand–Weil tipi bir fonksiyon ve Landau tipi ölçüt | [H] |
| 5 | operatör, Hilbert–Pólya | Yok | [H] |
| 6 | aile, Katz–Sarnak | Ad olarak yok. Dirichlet ailesinin tamamı tek hamlede ele alınıyor, ama istatistik değil aritmetik yoldan | [H] |
| 7 | Langlands çatısı | **Ana gövde**: `AutomorphicArithmetic`, `AutomorphicSpectrum`, `ThetaCorrespondence`, yerel Langlands, taban değişimi | [K] |
| §8 | Weil, fonksiyon cismi | **Ad benzerliği, içerik değil**: `WeilBound` Weil'in açık formülü veya eğriler için RH değil; `CharZeroFunctionField` bir çeşitlemenin fonksiyon cismi | [K] |

### Yanıltıcı ad benzerlikleri [K]

Bu çalışmanın okuru için en tehlikeli tuzak, aynı kelimenin iki ayrı nesneyi
adlandırması:

- **θ:** `s07_theta_korlugu.py`'deki θ bir normalizasyon üssü (x^θ).
  İspattaki theta, **theta fonksiyonları ve theta yükseltmeleri**
  (Weil temsili, Siegel–Weil). 18.663 dosya adında geçiyor; hiçbiri bizim
  θ'muz değil.
- **Weil:** §8'deki Weil, eğriler için RH ve pozitiflik ölçütü. İspattaki
  "Weil" çoğunlukla Weil grubu, Weil eşlemesi, Weil temsili. Topluluk
  sitesi `WeilBound`'un açık formülü içermediğini açıkça söylüyor.
- **Zeta:** 564 dosyadaki "Zeta" çoğunlukla yerel zeta integralleri.
- **Explicit:** "ExplicitConstants", açık formül değil.

---

## Asıl soru: uçurum nasıl aşılıyor?

Merdivenin merkezî gözlemi, her üst basamağın aynı **fonksiyon-cismi /
sayı-cismi uçurumuna** çarptığıydı (§8, 09). İspat bu uçurumu **fonksiyon
cismi tarafından geçerek aşmıyor** [H]: okunan bölümlerde Weil'in eğri
ispatının sayı cisimlerine taşınması, Frobenius'un bir analoğu ya da
Connes tipi bir aritmetik site yok.

Onun yerine yol şu gibi görünüyor [S]: sayı cismi tarafında kalıp, Langlands
karşılıklılığının bilinen ya da bu kütüphanede kanıtlanan parçalarını
(Galois temsilleri, theta yükseltmeleri, küçük rankta otomorfiklik) ve
aritmetik geometrik pozitifliği (Arakelov tipi hacim eğimleri) kullanarak
sıfırsız bölgeyi doğrudan kurmak.

Bu doğruysa merdiven için iki sonuç çıkar [S]:

1. **Üretim kuralı yön olarak doğruydu:** "bu nesneyi ne üretir?" sorusu
   7. basamağa çıkıyordu, ispat da oradan iniyor.
2. **"Eksik boyut" teşhisi yolu tarif etmedi:** merdiven, aşmanın fonksiyon
   cismi analojisinden geleceğini ima ediyordu. İspat (iddia edildiği haliyle)
   o köprüyü kurmadan sayı cismi tarafında ilerliyor. Bu, 09'daki
   "her basamak aynı uçuruma çarpar" cümlesinin bir **ön kayıt sınaması**
   olarak okunabilir: ispat geçerliyse cümle "çarpar" değil "fonksiyon cismi
   yoluyla aşılamaz göründü" diye düzeltilmeli.

---

## Röntgen'in gördükleri ve göremedikleri

Ölçülen [K]:

- 175.187 dosyanın tamamı okundu; 753.569 dosyadan dosyaya import çözüldü,
  156.253'ü Mathlib'e gidiyor, çözülemeyen 0.
- **Her modül `Main`'in import konisinde** (en derin zincir 43 adım). Bu
  yüzden dosya düzeyindeki koni "hangi kısım gerçekten kullanılıyor"
  sorusunu cevaplamıyor.
- Metin taramasında `sorry`, `admit`, `axiom`, `opaque`, `unsafe`,
  `native_decide`, `implemented_by`, `extern` **hiç yok**. Bu, güven
  sayfasındaki taramayla tutarlı. Kesin cevap değildir; o, derlemeden sonra
  `#print axioms` ile gelir.
- Kütlenin yarısı (`Development/AbelianVarietyTheory`, 8,2 milyon satır)
  abelyen çeşitlemeler kuramında.

Göremediği:

- Hangi teoremin hangi lemmaya dayandığı (taktikler ve tip sınıfları metinde
  görünmez). Bunun için derleme gerekir: tahmini 350–2.300 işçi-saat.
- İspatın doğruluğu.

---

## Ek: okuma turlarından (26 Kasım 2026)

Yukarıdaki harita dosya ve modül adlarından çıkarılmıştı. Sonra Röntgen'in okuma yarısıyla kodun kendisi, `Main.lean`'den
aşağı inen zincir boyunca dört turda okundu: yaklaşık 1.060 satır (kodun %0,006'sı), yedi modül notu, her cümle `dosya:satır`
atıflı. Kör ikinci okuyucu yalnız tur 1'i denetledi (12 cümlenin 11'i tuttu); tur 2–4 henüz yazar denetimli `[H]`.
Notlar ve atıflar Röntgen'in örnek sayfasında: <https://xinmurat.github.io/rontgen/ornekler/riemann-lean.html#tr>.

- **Tek ara önerme [K]:** beş ana teoremin hepsi `EveryCharacter`'a dayanır: her Dirichlet karakteri için Re s > ½'de
  L(s, χ) ≠ 0. RH'ye iniş klasiktir (fonksiyonel denklem, Gamma çarpanı, ilkel olmayan karakter için Euler çarpımı).
  Yani ispatın derinliği tamamen Dirichlet karakterleri ailesi üzerindedir: Tohum 3'ün nesnesi.
- **Asal çiftleri, ama elek değil [K]:** pencere sınırı (VWin) asal çiftleri (q, d) üzerinden tanımlanır: q ≡ 3 (mod 8),
  d ≡ 7 (mod 16). Çift bir "ev sahibi" yapısına girer; modül N = ekok(2^(e+2), m) · q · d (m karakterin modülü) ve alt grup, q ve d modunda
  **kareler** koşuluyla (Jacobi sembolleri = 1) tanımlanır. Sayılan şey asallar değil, bu alt grubun seçtiği **yardımcı
  abelyen cismin** karakterleri üzerindeki Galois kohomolojisi uzunluklarıdır. Asallar bir elek gibi süzülmez; ikinci
  dereceden kalan koşullarıyla bir cisim seçmek için kullanılır.
- **Merdivene etkisi [H]:** basamak 1'deki "elek yok" tespiti doğru kalır. Ama Tohum 3'le temas beklenenden yakındır:
  ispat Dirichlet karakterlerini ve ikinci dereceden kalanları, sıfırları kısıtlamak için yardımcı cisimler kurmakta
  kullanıyor. Tohum 3'ün sayısal deneyleri (karakter ortalamaları, Möbius yapısı) ile bu yardımcı cisimlerin karakter
  kümeleri yan yana konabilir: aynı (q, d) çiftleri için kaç çift karakter var, Möbius ağırlıklı toplamları nasıl davranıyor.
  *(29 Kasım: [KS-12](20-deney-tohum12-yardimci-asallar.md) olarak koşuldu.)*
- **"Literatür" katmanı [K/H]:** pencere sınırı, Bernstein–Zelevinsky, Jacquet–Shalika, Clozel saflığı, Artin
  karşılıklılığı gibi onlarca yayımlanmış teoremin adlarıyla kurulur. Okunan gövdeler bunların varsayım olarak eklenmediğini,
  kütüphanede kanıtlanmış terimlere dayandığını gösterir; o terimlerin içi okunmadı, kesin söz `#print axioms`'tadır.

## Bu çalışma için öneri

> Bu bölüm 26 Kasım önerilerini korur. Güncel öncelik sırası ve KS-05–08 deneyleri aşağıdaki 29 Kasım güncellemesindedir.

- **Bir sonraki deney adayı [S]:** Tohum 3'ün sayısal Dirichlet karakter
  deneyleri ile ispatın `CharacterBoxes` katmanındaki ilkel/ilkel olmayan
  ayrımı yan yana konabilir. İspattaki Euler çarpanı adımı, Tohum 3'teki
  Möbius yapısının taşınmasıyla aynı soruya bakıyor olabilir.
- **09'a not:** Yukarıdaki ön kayıt sınaması, ispatın durumu netleşince
  (derleme + `#print axioms` + uzman incelemesi) sonuçlandırılmalı.
- **Denetime eklenecek iddia:** "Merdivenin her üst basamağı aynı uçuruma
  çarpar" iddiası, bu ispat geçerli sayılırsa [H]'den daha zayıf bir
  katmana düşmeli.

---


## Güncelleme — 29 Kasım 2026: karakter toplamından büyüme sınırına

Bu ek, 26 Kasım haritasını 28–29 Kasım kaynak açıklamalarıyla karşılaştırır. [K] burada tanımın veya kaydın doğrudan görüldüğünü, [H] bağlantıya ilişkin yorumu, [S] henüz sınanmamış deneyi belirtir. Tam Lean derlemesi, çekirdek denetimi veya tüm ispatın doğrulanması yapılmadı. İncelenen yerel Git geçmişinde 54f24d40f → b9b67d18a değişimi export planı ve betikleri ekliyor; lean/ kaynak ağacını değiştirmiyor. Yeni gelişme esas olarak açıklama ve bağımlılık verisidir.

### Önceki haritanın iki düzeltmesi

- [K] Salt metin taraması bildirim bağımlılıklarını tam çıkarmaz; fakat artık indirilen export verisindeki seçilmiş ispat gövdeleri okunabiliyor. P01 kaydı, ana sonuçtan classSel ve aile kuruluşuna bir kullanım yolunu kaynak/export üzerinden izliyor. Bu veriyi okumak, onu bağımsız bir çekirdekte yeniden doğrulamak değildir. Sorgulanmamış hedefler bağımlılıksız yaprak sayılmaz.
- [H] “Tamamen 7. basamakta” eski okumanın fazla sıkıştırılmış ifadesidir. Üst aritmetik/geometrik yapı 7. basamakla ilişkilidir; aşağıya inişte karakter dikgenliği, von Mangoldt toplamları, Mellin dönüşümü, büyüme sınırları ve Landau yöntemi görünür. Bu bağlantı, elek, GUE veya Hilbert–Pólya mekanizmasının kullanıldığını göstermez. “Her basamak aynı uçuruma çarpar” sınaması hâlâ açık kalır.

### Tohum 3'ten ramp ve Mellin'e

[K] CharFamily.lean:10–46 şu nesneleri tanımlar:

    rampχ(y) = Σ[n≤⌊y⌋] Λ(n)χ(n) max(y/n−1, 0)
    Gm(y) = Σ_i a_i Re Gchi(χ_i,y),  a_i > 0.

Gchi, ramp toplamına analitik düzeltmeler ekler: aşikâr karakterde −y log y+(1+γ)y; diğerinde y·L′(1,χ)/L(1,χ). CharFamily ayrıca N_i=1 veya χ_i≠1 koşulunu taşır. Dolayısıyla herhangi bir aşikâr bileşik-modül karakterini bu aileye doğrudan koyamayız.

[K] MellinRamp.lean:10, n≥1 ve Re s>1 altında

    ∫₁∞ max(y/n−1,0)y^(−s−1)dy = n^(−s)/(s(s−1))

ifadesini verir. P06 açıklaması, Λ ağırlıklı seriyi logaritmik türeve bağlayan yolu ve toplam/integral değişiminin koşullarını açar. Tek rampanın dönüşümü, sonsuz toplamı koşulsuz integralin içine taşıma izni değildir.

[H] Tohum 3'ün asal-zeta/log L hattına en yakın yeni geçiş budur: asal toplamı → asal kuvvetlerini içeren Λ toplamı → ramp ile yumuşatma → Mellin/logaritmik türev. Bu, klasik nesneler arasında öğretici bir bağlantıdır; yeni teorem iddiası değildir.

### Frekans ile büyümenin farklı soruları

[K] s07_theta_korlugu.py aynı verinin farklı normalizasyonlarında FFT tepe konumlarını karşılaştırır. CoreGm.lean:12 ise EAtH ve CoreAtH girdileri altında yeterince büyük x için Gm(x)≤x^(1/2+(eD+eL+7)ε) sonucunu taşır. Bu gerçek değerli toplamın tek taraflı üst sınırıdır; |Gm| sınırı diye değiştirilemez.

[H] FFT tepeleri ile büyüme üssü farklı bilgileri okur. Yeni kaynak yolu, önceki deneyi çürütmez; o deneyin ölçmediği büyüme bilgisinin sıfırsızlıkla ilişkisini açıklar. Sentetik x^β cos(γ log x) sinyalinde γ frekans, β zarf büyümesidir; bu model gerçek zeta kalanı veya bir RH karşıörneği değildir.

[K] WindowHypOfRpow.lean:27'nin girdisi, her Y₀ için Y≥Y₀ bulunup [Y,Y^(1+δ)] boyunca üst sınırın sağlanmasıdır. Bu, bütün yeterince büyük x'lerde sınır demek değildir. CharFamily.lean'deki WindowHyp bir pozitif majorantın ağırlıklı integralini sınırlar. Sonlu sayıda iyi pencere gözlemek bu nicemleri doğrulamaz.

### Yer ağırlıkları ve log p

[K] DataArith.lean:39–40, lw(w)=log N(w)/[K:ℚ] tanımını verir. P03 kaynak incelemesi, ilgili koşullarda Σ_{w|p}lw(w)e(w)=log p normalizasyonunu izler. [H] Bu, projenin Λ ve normalizasyon tartışmasına öğretici bir temas sağlar: yer katkıları asal başına logaritmik birime dönüştürülür. Yerel katkılar aynı değilse ağırlık özdeşliği bütün toplamı tek bir ortak katkıya indirgemez.

[K] Ga, Gm ve shaLen farklı nesnelerdir. Ga'nın gain−tau yapısı ve drop filtresi genel Ga≥0 çıkarımına izin vermez. P01'in fills aktarımını izlemesi, gain/tau'nun bütün geometrik tahminlerini veya ana ispatı doğrulamak değildir.

### Önerilen deneyler — henüz çalıştırılmadı

1. **KS-05 [S]: ramp/Mellin aktarımı.** Önce sonlu Λχ toplamını doğrudan ve parçalı integral üzerinden karşılaştır; sonra kesme/kuyruk hatasını ayrı değerlendir. Tohum 3'ün doğal devamı. Önce Λ asal kuvvetlerini ve y=n sınırlarını kontrol et.
2. **KS-06 [S]: frekans–büyüme ayrımı.** Bilinen β,γ ile sentetik sinyallerde aynı örnek bütçesiyle FFT ve zarf tahminini karşılaştır. Kontroller geçmeden gerçek asal kalana geçme; sonlu veriden RH çıkarma.
3. **KS-07 [S]: pozitif ağırlığın iptal kontrolü.** Aynı karakteri iki kopya alıp eşit pozitif ve zıt işaretli ağırlıkları karşılaştır. Amaç pozitiflik kaldırılınca sıfır bilgisi toplamda nasıl silinebilir sorusudur; gerçek L-sıfırlarının varlığını varsaymaz.
4. **KS-08 [S]: iyi pencereler dışındaki körlük.** İyi pencerelerde özdeş, aralarda farklı büyüyen iki sentetik fonksiyon kur. İyi-pencere ölçümünün küresel davranışı ayıramamasını sınar; Landau ölçütünü çürütmez, çünkü keyfi fonksiyonlar onun analitik koşullarını taşımaz.

Önce KS-05; ardından KS-06. KS-07 ve KS-08, aktarımın sınırlarını gösteren düşük maliyetli karşı kontrollerdir. Tam Kıyas sözleşmeleri, eleme listesi ve eşleşmeler: [yeni tohumlar](12-lean-sonrasi-kiyas-tohumlari.md). Bunlar kilitlenmiş Mizan önkayıtları veya deney sonuçları değildir.

Yardımcı (q,d) deneyi sonraki aşamaya bırakılır: kalan sınıfları dışında q | d+1, büyüklük pencereleri ve PairGood gibi analitik koşullar vardır. Küçük uygun iki asal seçmek gerçek Host/VWin verisi kurmaz.

### Yerel kaynak izi

Aşağıdaki yollar riemann-lean deposuna göredir; Röntgen çıktıları yerel çalışma kayıtlarıdır, kalıcı yayımlanmış kaynak olarak sunulmaz:

- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean:10–46
- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/MellinRamp.lean:10–11
- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:27
- lean/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean:12
- lean/src/Formalism/LocalRingCardinality/DataArith.lean:39–40
- rontgen-out/okuyucu-simulasyonu/yol-plani/P01-KAPANIS.md, P03-LW-NORMALIZASYON.md, P06-ANALITIK-ALTYAPI.md, OKUMA-YOLU.md — dondurulmuş kopyaları yayında: [P01](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P01-KAPANIS.html#tr), [P03](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P03-LW-NORMALIZASYON.html#tr), [P06](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P06-ANALITIK-ALTYAPI.html#tr), [okuma yolu](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/OKUMA-YOLU.html#tr); bütün kayıtlar [kanıt dizininde](https://xinmurat.github.io/lean-reader/#tr)
- rontgen-out/lean-export/STATUS.md ve P01-EXPORT-ZINCIR.json (ikincisi yol-plani altında).

---

## Kaynaklar

- Alpöge, *Remark* (4 s.), alpo.ge/remark.pdf, 20 Kasım 2026.
- Lean kaynağı: alpo.ge'deki 14 arşiv parçası; ayna github.com/tamnd/riemann-lean.
- Topluluk anlatımı: riemann.tamnd.com/proof/ ve /trust/ (denetlenmemiş taslak).
- Lean FRO ve Mathlib Initiative ortak açıklaması, 21 Kasım 2026 (ikincil
  kaynaklardan aktarıldı).

## KS-05 çalışma sonucu — 29 Kasım 2026

Yukarıdaki “çalıştırılmadı” ifadeleri tasarım anını kaydeder. [Sonuç raporu](13-deney-tohum5-ramp-mellin.md) — Sonlu ramp/Mellin kontrolleri geçti; KS-06–08 bekliyor. RH veya Lean doğrulaması yapılmadı.

## KS-06 — 29 Kasım 2026

[Sonuç raporu](14-deney-tohum6-frekans-buyume.md) — 48 sentetik örnek ve 16 grup kontrolü geçti. Önceki bekliyor kayıtları tarihseldir; KS-07/08 hâlâ bekliyor.

## KS-07 — 2026-11-29

[Sonuç raporu](15-deney-tohum7-pozitiflik-iptal.md) — 14/14 sembolik kontrol geçti. Pozitif ağırlık tek başına yeterli değil; rezidü yapısı da gerekli. Önceki bekliyor kayıtları tarihseldir; KS-08 bekliyor.

## KS-08 ve seri kapanışı — 2026-11-29

[Sonuç ve dört deneyin özeti](16-deney-tohum8-pencere-korlugu.md) — 18/18 kontrol geçti. KS-05–08 tamamlandı; önceki bekliyor ifadeleri tarihsel kayıt. Sonuçlar sonlu/sentetik/sembolik kapsamda, RH veya Lean doğrulaması değil.


## Kısa ispattan sonra — 29 Kasım 2026

Bu ek, aynı ispatın kısa yeniden yazımının (lsernau/grh-lean @ 72fead10; okunabilir baskı yaklaşık 477 bin satır) ayrı bir
yolda okunmasından ve iki sürümün karşılaştırılmasından gelir. Kayıtlar: <https://xinmurat.github.io/lean-reader/kisa/#tr>;
vaka: <https://xinmurat.github.io/case-study-lean-reader.html#tr>. [K] kaynakta doğrudan görüldü, [H] yorum, [S] sınanmadı.
İspatın doğruluğu değerlendirilmedi.

### İki sürüm, bir iskelet [K/H]

- [K] `Statements.lean` iki sürümde bayt bayt aynı; ara bildirimlerde ortak ad yok. Kısa sürüm yeniden adlandırma değil,
  yeniden yazım.
- [H] Özetin "değiştirildi" dediği üç parça iki kaynakta da okundu; üçünde de ilke aynı, araç sade: kafes eğimleri → tek Gram
  determinantı ve çarpım formülü; x^400'e kadar bütün Sha → yalnız tek sınıflar; formal grup tahminleri → θ(ϖz) için açık normal form.
- [H] İki sürümde ortak altı fikir yazıldı (tek yönlü sınır; yardımcı kuadratik cisim; zorunlu bölünebilirlik; boyut–bölünebilirlik
  çatışması; m ≈ √x yinelemesi; yardımcı garantiler). Adsız bu iskeleti gören okuyucular, iki sürümün somut adımlarını özetlerle
  12/12, kaynaktan ham bildirimlerle 11/12 doğru fikre yerleştirdi. Tek model okuyucu, tek koşum; adımları düzenleyici seçti.

### Merdivene dört etki

1. **Weil engeli ve Stepanov–Bombieri [K + belge dışı].** [K] Kısa sürümün ana eşitsizlik dosyası, "boyuta karşı bölünebilirlik"
   yöntemi için Bombieri 1973'ü (*Counting points on curves over finite fields*, Sém. Bourbaki 430) gösteriyor
   (`grh/src/New/Reduction/MainInequality.lean:73`). Belge dışı (standart literatür): bu, sonlu cisimler üzerindeki eğriler için RH'nin
   Stepanov yöntemiyle verilen ispatıdır; C×C yüzeyini ve kesişim kuramını kullanmaz, yardımcı bir polinomun yüksek mertebeden
   sıfırlarıyla bölünebilirliği boyutla çatıştırır. [H] 01 §8, Weil yolunun ℚ'da C×C bulunmadığı için tıkandığını söyler. Bu ispat, kendi
   beyanına göre o yolu değil, yüzeye ihtiyaç duymayan kardeş yolu izliyor. 01'deki engel tespiti yanlış olmaz; ama "Weil'e giden tek
   yol" değildir. 09'daki "yedinci basamağın §8'e dönüşü" kapanışı bu yüzden iki kollu okunmalı: kesişim kolu (Weil) ve yardımcı
   polinom kolu (Stepanov–Bombieri).
2. **KS-07'nin ispattaki karşılığı [K/H].** [K] Kısa sürümde kalanın dönüşümü, s ≠ 1'de (n(s) − n'(s)) / (φ(q) s (1 − s)) kalıntısını
   taşır: n(s) L(s, χ)'lerin, n'(s) bükülmüşlerin sıfır mertebeleri (`grh/src/New/Reduction/Zeros/PrimeError.lean`, başlık). Bükülmüş sıfırlar
   ters işaretle girer. [H] KS-07 "pozitif ağırlık tek başına iptali engellemez" demişti; bu, iki sürümün de neden bükülmüş sıfırı olmayan
   bir kutuyla d seçmek zorunda olduğunun küçük ölçekli gösterimi. Uzun sürümde aynı görevi `PairGood`'un sıfırsız kutuları görüyor.
3. **7. basamağın rolü [H].** Kısa sürümün okumasına göre Galois temsilleri ve geometri (Shimura modeli, ℓ-adik kohomoloji) yalnız C
   teoremine, paydaları denetlemek için ve zayıflatılmış biçimlerde giriyor. İspatın motoru (boyut–bölünebilirlik çatışması, m ≈ √x)
   7. basamakta değil. Yukarıdaki 29 Kasım güncellemesindeki "tamamen 7. basamakta fazla sıkıştırılmış" düzeltmesi böylece somut bir
   dayanak kazanıyor.
4. **Asal çifti yalnız özgün sürümde [K].** Yukarıdaki "asal çiftleri (q, d)" ifadesi özgün sürüm için doğru. Kısa sürümde tek asal
   d ≡ q₀/2 − 1 (mod q₀), q₀ = 18480·q var; yardımcı cisim E = K(ζ), K = ℚ(√−d). "Elek değil, yardımcı cisim" yorumu iki sürümde de geçerli.

### Yeni tohumlar

Üç yeni Kıyas tohumu (KS-09–11) altı fikrin üçünü küçük ölçekte somutlaştırmak için: [yeni tohumlar](12-lean-sonrasi-kiyas-tohumlari.md#kısa-ispattan-sonra-ks-0911).
Hiçbiri ispatı sınamaz.

## KS-09–12 — 29 Kasım 2026

KS-09–11 ve 11. yazının bekleyen önerisi KS-12 koşuldu: [KS-09](17-deney-tohum9-chebyshev-ilkesi.md) 5/5, [KS-10](18-deney-tohum10-stepanov-parcalari.md) dört parçanın dördü (yöntemin kendisi açık), [KS-11](19-deney-tohum11-kazanc-maliyet.md) 4/4, [KS-12](20-deney-tohum12-yardimci-asallar.md) 5/5. Yukarıdaki "çalıştırılmadı" ifadeleri tasarım anının kaydıdır.

## Güncelleme — 11 Aralık 2026: derleme, aksiyomlar ve `anyGeometry`

**Kaynak uyarısı:** Bu bölümdeki bulgular bu projede koşulmadı. İkincil bir ön inceleme notundan aktarılıyor. O notun dayandığı bağımsız denetim *arXiv 2611.37492* (Independent build and dependency audit of the Alpöge RH Lean archive). Etiketler aktarılan bulgunun kaynakta nasıl verildiğini gösteriyor. Asıl makale okunup sonuçlar teyit edilmeden, hiçbiri bu projenin kendi [K] ölçümü sayılmamalı.

- **Derleme [K, aktarım]:** Arşiv Lean 4.33.1 ile hatasız derleniyor. Yukarıdaki "tam derleme yapılmadı" ifadeleri tarihsel kayıttır.
- **`#print axioms` [K, aktarım]:** Ana teorem Mathlib'in `RiemannHypothesis` tipine sahip. Yalnızca standart üç aksiyoma ulaşıyor: `propext`, `Classical.choice`, `Quot.sound`. Böylece "kesin söz `#print axioms`'tadır" diye bekletilen nokta yanıtlanmış oluyor. `sorryAx` ya da projeye özgü bir aksiyom yok.
- **Nielsen bulgusu [K, aktarım]:** Değeri `True` olan `anyGeometry` predikatı ispatın bağımlılık kapanışında. Anlamlı geometri verisini taşıyan `geoOf` ise değil.
- **Denetimin hükmü [H]:** Arşivi çekirdek kabul etmiş, ama arşiv anlaşılmış değil. Nielsen eleştirisi de ispatın geçersiz olduğunu göstermiyor. Açık kalan kontrol, geometri sertifikasının fiilen kullanılıp kullanılmadığı: `True` predikatı ilgili adımı boşa düşürüyor mu? Bu kontrol henüz koşulmadı. Koşulursa sonuç doğrudan [Merdivene dört etki](#merdivene-dört-etki)'nin 3. maddesine bağlanır. 7. basamağın (Galois/geometri) ispattaki yükü zaten zayıf okunmuştu; boşa düşüyorsa bu okuma güçlenir.

### Merdivene etkisi

- [H] Yukarıdaki "09'a not" ile "Denetime eklenecek iddia" önerileri, derleme ve aksiyom koşulu açısından artık bekletilmiyor. Uzman incelemesi koşulu ise hâlâ açık. Tek başına çekirdek kabulü, "her üst basamak aynı uçuruma çarpar" iddiasını düşürmeye yetmez.
- [S] Aynı "ifade sadakati" bakışı `Statements.lean`'e de uygulanabilir. Beş ifade Mathlib tanımlarına dayandığı için risk düşük görünüyor; yine de varsayımların boş yere doğru olmadığı ayrıca kontrol edilmeli.
- 7 Aralık'taki abc duyurusu (41 dosya, ispatların tamamı `sorry`) bu yazının kapsamı dışında. Duyurulan sonuçlardan "Dirichlet GRH'ye ikinci yaklaşım" ise ifadesi yayımlandığında Tohum 3 hattıyla karşılaştırılmaya aday.
- **13 Aralık 2026 eki.** İfadeler arşivi indirildi ve abc ifadesinin sadakati okundu (derleme yok): ifade boş yere doğru değil, tanımları standart ve bilinen sanıdan güçlü (açık sabitli, etkin biçim); sayısal sınama bilgi vermiyor, çünkü en küçük sabit 2^2^2^90. Ayrıntı ve okunmayanlar: [denetim notu](../../audit/alpoge-abc-statement-fidelity-2026-12-13.md).
