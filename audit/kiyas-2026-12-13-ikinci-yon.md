# Kıyas üretimi: "ikinci aritmetik yön" (2026-12-13)

**Sorun (tek cümle).** §9'a göre eksik boyut, çarpmadan bağımsız ve bütün asalların logaritmalarının tek bir nesne olduğu ikinci bir aritmetik yöndür. Son grafikler (Şekil C–H) ve KS-34 bu yönü nerede arayacağımızı daraltıyor. Hangi sınanabilir sorular bu yönün izini ya da yokluğunu ölçebilir?

**Elimizdeki bulgular.**
- Asal başına logaritmalar (Fermat bölümleri) tek tek düzenli. Birlikte gürültü gibi görünüyorlar.
- Karşılıklı çiftler bağımsız (KS-34).
- Şekil G'deki tekrar ortak çarpandan geliyor, yani yine çarpma.
- Şekil H'de çarpma ekseni dolan bir ızgara. Toplama ekseni ise sonlu sayıda sütundan oluşuyor.

**Üretim koşulları.**
- Operatörler: O1, O2, O4, O7.
- Model: claude-opus-5-5. Tohum: fresh.
- Çürütülmüş örüntüler: KS-27–34.
  - Kaba istatistiklerde asala özgü bir iz bulunamadı.
  - KS-29'daki sapma, eşlenmiş kontrolle ortadan kalktı.
- Doğrulama aracı (validator) yok; sözleşme elle izlendi.

**Literatür taraması (2026-12-13, web).**
- **Evertse (1984):** x + y = z'nin, s asaldan oluşan ortak çarpansız tam sayılardaki çözüm sayısı en fazla exp(4s + 6). Bu bilgi ikincil kaynaktan alındı.
- **Erdős–Stewart–Tijdeman (Compositio 1988):** Bazı S kümelerinde exp((s/log s)^{1/2})'den fazla çözüm var.
- **Heath-Brown:** Sabit p için, ardışık u'lar üzerinde q_p(u)/p düzgün dağılıyor. Bu bilgi Ostafe–Shparlinski'nin atfından alındı.
- **Sabit a, değişen p:** Bu durum için bir sonuç bulunamadı. İlgili olabilecek iki kaynak var; ikisinin de yalnızca başlığı görüldü:
  - Hatada 1987: Fermat bölümlerinin mod 1 dağılımı.
  - arXiv:1409.2815: "Étude probabiliste des p-quotients de Fermat".
- **Sabit S için x + y = z'nin ortak çarpansız çözüm sayısı:** S ilk k asal olduğunda bu sayıları veren bir kaynak bulunamadı.

---

### Y1. Toplama ekseninin dolma hızı `[H-aday]` (O4, limit; Şekil H'den)

**İddia.** S = ilk k asal ve k = 2…6 için, x + y = z'nin ortak çarpansız S-birim çözümlerinin sayısı N(k) hesaplanır. Ezber tahmin:
- log N(k) ile k arasındaki ilişki doğrusala yakın.
- Eğim, Evertse'nin üst sınırındaki 4'ten çok küçük.
- Değerler, Erdős–Stewart–Tijdeman'ın alt sınırının üstünde.

Şekil H'nin dilinde N(k), toplama ekseninin sütun sayısıdır. Çarpma ekseninin "boyutu" ise k'dir (asal sayısı). Oran log N(k)/k, iki eksen arasındaki dengesizliğin sayısal ölçüsü olur.

**İllet.** Şekil H iki lifi iki eksene ayırdı. Çarpma ekseninin rankı k. Toplama ekseninin büyüklüğü N(k). Eksik boyut olsaydı iki eksen dengeli olurdu.

**Kırılma noktası.**
- N(k) bir sayım; boyut değil.
- "Toplama ekseninin boyutu" yalnızca mecaz.

**En ucuz çürütme.**
- Arama 10¹⁰'a kadar yapılır; k = 6 için sınır 10⁸ olabilir.
- Her z için, x ≤ z/2 olan S-birimleri üzerinden bakılır.
- Ezber tahmin şu durumlardan biri olursa çürür:
  - log N(k) eğrisi doğrusal değil, belirgin biçimde kıvrık çıkarsa (ikinci dereceden terimin katsayısı kalıntı standart sapmasının 3 katını aşarsa);
  - eğim 2'yi aşarsa.
- Arama sınırına bağımlılık kontrolü: sınır 10 kat büyütülür. N(k) %5'ten fazla artarsa sonuç "sınıra bağımlı" olarak kaydedilir.

**Diğer alanlar.**
- **Hakem:** runtime.
- **Önceki literatür:** Evertse 1984 ve Erdős–Stewart–Tijdeman 1988 bu sayının üst ve alt sınırlarını veriyor. Yenilik, yalnızca sayıların §9 tablosundaki yeri. Kesin değerler muhtemelen literatürde var; tarama bunları bulamadı.

### Y2. Bir asalın türevi, bütün asallar boyunca: rastgele yürüyüş mü? `[H-aday]` (O2, ters çevirme; Şekil 9 sağ panel)

**İddia.** Sabit a = 2 ve 3 için, p ≤ 10⁷ asalları üzerinden kısmi toplam alınır:

S_a(X) = Σ_{p≤X} (q_p(a)/p − ½).

Ezber tahmin: S_a, bağımsız düzgün değişkenlerin rastgele yürüyüşü gibi davranır. Yani |S_a(X)| / √(π(X)/12), 20 logaritmik X noktasında, normal dağılımın %99 bandında kalır. Ayrıca S_2 ile S_3'ün artımları arasındaki korelasyon, karıştırılmış kontrollerin bandında kalır.

**İllet.**
- KS-34 karşılıklı çiftlere baktı.
- Bu tohum tek bir sütuna, yani bir sayının bütün asallardaki logaritmalarına bakıyor.
- Bütün asallara hizmet eden bir türev olsaydı, sütun boyunca bir birikim, yani sistematik bir kayma görülürdü.

**Kırılma noktası.** Rastgele yürüyüşten sapmanın nedeni Wieferich benzeri seyrek olaylar da olabilir. Bunlar ayrıca sayılır.

**En ucuz çürütme.** Yaklaşık 665 000 asal için pow(a, p−1, p²) hesabı; dakikalar sürer.

**Kontrol kolu.** Aynı p'ler için U(0, 1) değerleri, 200 tohum.

**Diğer alanlar.**
- **Hakem:** runtime.
- **Önceki literatür:** Hatada 1987 ve arXiv:1409.2815 ilgili olabilir; okunmadı. Sonuç yayımlanırsa önce bunlarla karşılaştırılmalı.

### Y3. Çarpım formülü zaten bir bağ; Fermat bölümleri için karşılığı yok `[S]` (O1)

**İddia.** Sıfırdan farklı her rasyonel x için çarpım formülü Σ_v log|x|_v = 0 bütün asalları ve gerçel yeri bağlıyor. Ama bağladığı şey değerlemeler, yani üsler. Şekil H'nin dikey ekseni (log z) gerçel yerin logaritması. Fermat bölümleri ise birimlerin p-sel logaritmaları. Onlar için bilinen bir "çarpım formülü" yok.

Eksik boyut, değerlemeler için zaten var olan bu bağın birimlerin logaritmalarına uzanması olarak okunabilir.

**İllet.** Adeller iki tür logaritmayı ayırıyor: değerleme ve birim.

**Kırılma noktası.** Bu ayrım ve adel kuramı iyi bilinen şeyler (Tate'in tezi, Connes). Tohum yalnızca bir konumlandırma.

**Neden [S].** Ucuz bir test yok.

**Önceki literatür.** Artin–Whaples çarpım formülü; Tate 1950; Connes 1999. Künyeler bu oturumda doğrulanmadı.

### Y4. Fonksiyon cisminde aynı resim `[S]` (O7, alt katman; tabloya karşı simetri adayı)

**İddia.** F₂[t]'de iki dönüşüm aynı grafikte çizilir:
- **Fermat bölümünün karşılığı:** her indirgenemez P için (f^{2^{deg P}} − f)/P mod P;
- **Tek türev:** d/dt.

d/dt bütün P'lere birden hizmet ediyor. Beklenti: satırlar d/dt aracılığıyla birbirine bağlanır. Yani Şekil 9'un F₂[t] karşılığında gürültü yerine bir yapı görülür.

Bu tohum "ikinci yön" sezgisinin tutarlılık sınaması olurdu. İkinci yönün var olduğu bilinen yerde, resmin farklı görünmesi gerekir.

**Kırılma noktası.**
- F₂[t]'de Frobenius f ↦ f² zaten tamamen tanımlı.
- Fermat bölümünün karşılığı farklı davranabilir: karakteristik p'de "p-türev" anlamını yitiriyor.

**Neden [S].** Doğru karşılığın tanımı netleşmedi.

---

## Elenenler

| Fikir | Neden |
|---|---|
| Bütün Fermat bölümlerini Σ_p q_p(a)/p biçiminde tek bir "evrensel türev"de toplamak | İlletsiz. Toplam bir türev kuralı (Leibniz) sağlamıyor; yalnızca bir sayı |
| Şekil G'deki tekrarı fraktal boyut olarak ölçmek | Şekil G'de çürüdü: periyodik bir kafes, fraktal değil |
| Şekil H'nin sütunları arasındaki boşlukların istatistiği | Sütunlar 1/9, 1/4, 1/3, 1/2 gibi bilinen rasyoneller; yeni bilgi yok |

## Çift geçişi

| Çift | İlişki |
|---|---|
| Y1–Y2 | bağımsız |
| Y1–Y3 | bağımsız |
| Y2–Y3 | ortak illet (birim logaritmalarının bağlanması) |
| Y2–Y4 | ortak illet (tek türev ile çok türev) |
| Y3–Y4 | bağımsız |

**Özet:** 4 tohum, 3 bağımsız bahis.

**Önerilen sıra:**
1. Y2: en ucuz ve doğrudan "bağ" sorusu.
2. Y1: sayım, Şekil H'yi sayıya çevirir.
3. Y4: önce tanım işi.
4. Y3: yalnızca metin.
