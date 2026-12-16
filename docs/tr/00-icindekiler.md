# İçindekiler ve Okuma Haritası

*sieve-to-spectrum — bir çarpım tablosunun asallar hakkında söyleyebileceklerinin
haritası, Eratosthenes eleğinden Langlands programına.*

> 🌐 **Dil / Language:** **Türkçe** · [English](../en/00-contents.md)

---

## Bu depo nedir

Tek bir elementer nesneden — A = {1..N} kümesinin çarpım tablosundan — yola
çıkıp, her adımı kodla doğrulayarak, sayı teorisinin üç yüzyıllık ana hattını
yeniden türeten bir çalışmanın kaydı. Beş hipotez çürütüldü ve saklandı; on
küsur klasik sonuç yeniden bulundu; ve tek bir ölçüt her şeyi bir arada tuttu:
**toplam mı okuyorsun, lif mi?**

Burada yeni bir teorem iddiası yok — ve olmaması, çalışmanın en güçlü yanı.
Değer, bir çarpım tablosunun ne kadar derine indiğinde ve dürüst bir
araştırmanın çürütmeleriyle nasıl ilerlediğinde.

---

## Nereden başlamalı

Okuma yolunuz ilginize göre değişir:

**Matematiği baştan sona izlemek istiyorsanız:**
`01` → `02` → `08` → `09`. Ana yazıyla başlayın, sonra lif merdivenini ve
uzantılarını okuyun. Bu, çarpım tablosundan Langlands'a giden tam yaydır.

**Metodolojiyle (nasıl çalışıldığı) ilgileniyorsanız:**
`03` (Kıyas ideasyon) → `04`–`07` (dört deney) → `audit/mizan-denetim.md`.
Bu yol, önkayıt-önce disiplinini, çürütmeleri ve konfaund kontrollerini
gösterir.

**Sadece en çarpıcı sonucu görmek istiyorsanız:**
`01`'in §7'si — bir çarpım tablosundan türeyen toplamın, Riemann zeta'nın ilk
altı sıfırını sapma < 0,05 ile vermesi. Kodu: `code/s07_zeta_sifir_spektrum.py`.

---

## Yazılar

### Ana hat

**`01-carpim-tablosundan-riemann-sifirlarina.md`** — Ana yazı, 9 bölüm.
Çarpım tablosu → Sundaram eleği → Dirichlet bölen problemi → Möbius tersi →
zeta sıfırları → Weil → Connes. İki çürütme bölümü içerir (§3: "2" Goldbach
değil transpoze; §5: tek fark yetmez). Ölçüt: toplam mı, lif mi.

**`02-lif-merdiveni.md`** — Asallığın dört yüzü. Çarpım lifi (bireysel, d(n)),
faz lifi (konumsal), torus (ilişkisel, GUE), sıfır kümesi (spektral). Her
basamak asallığın farklı bir özelliğini okur.

### Merdiven serisi (soyutlama basamakları)

**`08-merdiveni-uzatmak.md`** — Lif merdiveninin üretim kuralı: "bu nesneyi ne
üretir?" Beşinci basamak (operatör, Hilbert–Pólya) ve altıncı (aile,
Katz–Sarnak) bu kategorileştirme kuralıyla türetiliyor.

**`09-yedinci-basamak-langlands.md`** — Yedinci basamak: aileleri üreten çatı —
motifler ve Langlands programı. Merdiven §8 (Weil, fonksiyon cisimleri) ile
döngüye kapanır. Tam basamak dizisi: çarpım → faz → torus → sıfır → operatör
→ aile → Langlands.

**`11-alpoge-ispati-ve-merdiven.md`** — Alpöge'nin Kasım 2026 Lean ispat
iddiasının (RH ve Dirichlet GRH) merdivenle haritası. İspat 7. basamakta
duruyor; 1–3, 5, 6 yolda yok; "θ", "Weil" gibi ad tuzakları. 09'daki
"uçurum" cümlesi için bir ön kayıt sınaması. İspatın doğruluğu
değerlendirilmez.

**`12-lean-sonrasi-kiyas-tohumlari.md`** — Lean okumasından küçük, önkayıtlı
kontrollere çevrilen dört tohum (KS-05–08). Tohum kaydı [S] olarak kalır;
sonuçlar 13–16'da. Ek bölümler: KS-09–11 ve abc duyurusundan sonra KS-13.

### Metodoloji ve deneyler

**`03-kiyas-ideasyon-raporu.md`** — Kıyas metoduyla yeni-fikir taraması. Dört
tohum, her biri illet + kırılma noktası + en ucuz çürütme + prior art ile.

**`04-deney-tohum4-goldbach-spektrum.md`** — Goldbach lifi (i+j) spektrumu.
Önkayıt: zeta taşımaz. Sonuç: doğrulandı (tepe/taban 1,89 vs çarpım lifi 11,09).

**`05-deney-tohum3-dirichlet-karakterleri.md`** — (a,d) genellemesi + Möbius
yapısı Dirichlet karakterlerine taşınıyor mu? Sonuç: evet (7/7 sınıf, döngüsel
olmayan gruplar dahil). Tek pozitif deney — iç tutarlılık kanıtı.

**`06-deney-tohum2-farey-dik-lif.md`** — Dik lif / Farey asalları görür mü?
Sonuç: hayır (gcd yapısı, asallık değil). Bir konfaundun (q-dağılımı) kontrol
arıyla ayrıştırılması.

**`07-deney-tohum1-erdoskac-gue.md`** — Erdős–Kac ile GUE arasında köprü var
mı? Sonuç: hayır (farklı olasılık sınıfları). Tamsayı-ızgara artefaktının
elenmesi.

**`13-deney-tohum5-ramp-mellin.md`** — KS-05. Sonlu Λχ ramp toplamı ile Mellin
dönüşümü uyuşuyor (10 birleşim, en büyük fark 1,6×10⁻⁴²); bozuk kontroller
yakalanıyor; kesme hatası ayrı bir sonuç.

**`14-deney-tohum6-frekans-buyume.md`** — KS-06. FFT tepesi sentetik sinyalin
frekansını buluyor, büyüme üssünü bulmuyor; ayrı bir zarf ölçümü buluyor
(48/48 örnek).

**`15-deney-tohum7-pozitiflik-iptal.md`** — KS-07. İşaretli ağırlıklar bir
katkıyı silebilir; rezidüler zıtsa pozitif ağırlıklar da iptali önlemez
(14/14 tam kontrol).

**`16-deney-tohum8-pencere-korlugu.md`** — KS-08. Her iyi pencerede eşitlik,
pencerelerin arasındaki davranışı belirlemez (18/18 tam kontrol). Seriyi dört
deneyin özetiyle kapatır.

**`17-deney-tohum9-chebyshev-ilkesi.md`** — KS-09. Bölünebilirlik ile boyut çatışınca asal toplamı yukarıdan sınırlanır (5/5, tam tamsayı).

**`18-deney-tohum10-stepanov-parcalari.md`** — KS-10. Stepanov yönteminin dört parçası 𝔽_p'de (4/4); yöntemin kendisi açık.

**`19-deney-tohum11-kazanc-maliyet.md`** — KS-11. Doğrusal kazanç, karesel maliyet: ½ üssü (4/4, karikatür model).

**`20-deney-tohum12-yardimci-asallar.md`** — KS-12. Özgün sürümün asal çiftleri Tohum 3'ün dört karakterine iniyor; kısa sürümün ayrışma iddiası 256 asalda doğrulandı (5/5).

**`21-deney-tohum13-abc-kalite.md`** — KS-13. Çarpım tablosu eleği abc kalitesini c ≤ 10⁴ boyunca okuyor; kontroller geçti, önkayıtlı iddia P1 çürüdü (19/22 = %86,4 < %90).

**`22-deney-tohum14-golgenin-iki-yuzu.md`** — KS-14a/b. Radikal toplamının hata terimi γ/2'de tepeler gösteriyor (KS-14a'da kontrol işlemedi; KS-14c'de düzgün kontrol ve 10⁸'e kadar yeni veriyle doğrulandı); 𝔽_p[t]'de Mason–Stothers 2,6 milyon üçlüde istisnasız.

**`23-deney-tohum15-tablo-turevi.md`** — KS-15. Tablonun Leibniz türevi a ve b'nin kuvvetli kısımlarını yakalıyor, c'ninkini kaçırıyor (medyan κ = 0); eksik tam olarak a·Δ toplamsallık kusuru. 𝔽₂[t]'de κ_F = 1.

**`24-deney-tohum16-moire-bantlari.md`** — KS-16. r → 1 limitinin moiré bantları toplama lifleri; asal çiftler hakkında r(s) ve Hardy–Littlewood'un ötesinde bilgi taşımıyor (Tohum 4 ile aynı negatif sonuç).

**[Makale: Çarpım Tablosunun İki Lifi](../../paper/tr/iki-lif.md)** — Deponun sonuçlarını tek bir anlatı makalesinde topluyor (İngilizce asıl metin: [`paper/en/two-fibers.md`](../../paper/en/two-fibers.md)).

**[Not: Asallık, bir çarpım tablosundaki boşluk](../../paper/tr/bosluk-tanimi.md)** — KS-79, 80, 94 ve 95'i topluyor: tam sayılarda, kongrüans monoidlerinde ve reel çarpımsal sistemlerde boşluk tanımı, kesin ve toleranslı okumayla; neyin bilindiği ve neyin bulunamadığı (İngilizcesi: [`paper/en/gap-definition.md`](../../paper/en/gap-definition.md)). Eşi olan [önermeler ve kanıtlar](../../paper/tr/bosluk-tanimi-kanitlar.md), bunun ne kadarının kanıtlanabildiğini ve kanıtın nerede durduğunu söylüyor; bir matematikçi tarafından denetlenmedi (İngilizcesi: [`paper/en/gap-definition-proofs.md`](../../paper/en/gap-definition-proofs.md)).

**`25-yontem-vaka-calismasi.md`** — Taslak. Yöntemsel katkı: keşif matematiğinde önkayıt, kayıttaki altı olay (çürüyen iddia, işlemeyen kontrol, kapı hatası, hash sorunu, literatürün düzelttiği iddialar).

---

## Deney sonuçları özeti

| tohum | soru | sonuç |
|---|---|---|
| 3 | (a,d) → Dirichlet karakterleri | **pozitif** — iç tutarlılık |
| 4 | Goldbach lifi zeta taşır mı | negatif — toplama lifi değil |
| 2 | Farey asalları görür mü | negatif — yalnız gcd |
| 1 | Erdős–Kac ↔ GUE köprüsü | negatif — farklı sınıf |
| KS-05 | sonlu ramp toplamı ↔ Mellin dönüşümü | geçti — sonlu sayısal tutarlılık |
| KS-06 | sentetik sinyalde frekans ve büyüme | geçti — yalnız sentetik |
| KS-07 | pozitiflik ve iptal | geçti — tam sembolik |
| KS-08 | iyi pencereler ve küresel sınır | geçti — tam, sentetik |
| KS-09 | Chebyshev ilkesi: bölünebilirlik ↔ boyut | geçti — tam tamsayı |
| KS-10 | Stepanov yönteminin parçaları | parçalar geçti — yöntem açık |
| KS-11 | kazanç/maliyet dengesi ve ½ | geçti — karikatür model |
| KS-12 | yardımcı asallar ve karakterler | geçti — yalnız kalan aritmetiği |

Üç negatif birlikte kurgunun sınırını çizer: **asalları gören gönderim
çarpımsal olmalı** (toplama i+j ve oran i/j görmez), ve istatistiksel
basamaklar aynı nesneye indirgenemez. Bir pozitif iç tutarlılığı doğrular.

KS-05–12, Lean okumasının arkasındaki klasik mekanizmaların öğretici
kontrolleridir; RH'nin ya da Lean ispatının sınaması değildir. Her biri neyi
gösteremediğini ayrıca yazar.

---

## Kod

Her betik bir bölüme (`sNN_` öneki) ya da bir deneye (`tohumN_`) eşlenir.
Gereken: `numpy`, `sympy`, `mpmath`, `scipy`. Tam liste ve açıklamalar için
ana `README.md`'ye bakın.

En hızlı başlangıç:
```bash
pip install numpy sympy mpmath scipy
python code/s07_zeta_sifir_spektrum.py    # sıfırları okur (en çarpıcı)
python code/tohum4_goldbach_spektrum.py   # negatif sonuç, önkayıtla
```

---

## Denetim

**`audit/mizan-denetim.md`** — Mizan metoduyla iddia denetimi. 14 iddia, kanıt
katmanlarıyla (Kanıtlanmış / Makul Hipotez / Spekülatif). Dört öz-düzeltme
append edilmiş — süreç boyunca fazla-güçlü kurulan iddiaların düzeltilmesi.

**`audit/ks05-…ks08-protocol-2026-11-29.md`** ve **`audit/ks0N-results/`** —
KS-05–08'in her çalışmadan önce yazılmış protokolleri ve kod/protokol
SHA-256'larıyla birlikte ham sonuçlar.

---

## Dürüstlük kaydı

- 5 hipotez çürütüldü, hiçbiri savunulmadı (§3, §5, ve Tohum 1, 2, 4)
- 4 kez yazarın kendi fazla-güçlü iddiası düzeltildi (denetim dosyasında)
- 2 konfaund yakalandı (Tohum 1 tamsayı-ızgara, Tohum 2 q-dağılımı)
- Her prior-art iddiası web aramasıyla doğrulandı; her "yeni" bulgu literatüre
  bağlandı
- Her deney önkayıt-önce-deney-sonra disipliniyle (HARKing'e karşı)

Bu depo, kazanan hatları kadar çürütülen hipotezleri ve düzeltmeleri de
gösterir. Neyin denenip elendiğini görmek, çalışmanın güvenilirliğinin
parçasıdır.
