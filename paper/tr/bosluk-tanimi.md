# Asallık: bir çarpım tablosundaki boşluk

*2026-12-15 ve 16 tarihli dört koşuyu (KS-79, KS-80, KS-94, KS-95) toplayan not. Buradaki her şey temel aritmetik. Yenilik iddia edilmiyor; neyin bilindiği ve nereden bilindiği her bölümde söyleniyor, son tabloda toplanıyor. İngilizcesi: `../en/gap-definition.md`.*

## 1. Tanım

1'den büyük reel sayılardan oluşan bir dizi alın. Diziyi bir tablonun üstüne ve yanına yazın, tabloyu çarpımlarla doldurun. Dizinin bir elemanı tablonun içinde hiçbir yerde görünmüyorsa o eleman bir **boşluk**tur.

Hiç bölme yapılmıyor ve hiçbir elemanın tam sayı olması gerekmiyor. 2'den başlayan tam sayılar için boşluklar asallardır. Tanım proje sahibinin; ona sorulan soru, başka diziler için ne verdiği ve başka bir diziden tam sayılara giderken yolda ne olduğuydu.

İki okuma kullanılıyor. **Kesin:** bir eleman, iki elemanın çarpımına eşitse örtülüdür. **ε toleransıyla:** iki elemanın bir çarpımı ona ε kadar yakınsa örtülüdür.

## 2. Bir kuramın bulunduğu yerde tanım onunla örtüşüyor

| Dizi | Boşluklar | Karşılaştırmanın kaynağı | Koşu |
|---|---|---|---|
| 2'den başlayan tam sayılar | asallar | – | KS-79 (2000'e kadar 303; 10⁴'e kadar 1229) |
| Çarpmaya kapalı, a mod b'ye denk tam sayılar | aritmetik kongrüans monoidinin indirgenemezleri | Hartzer, O'Neill, arXiv:1606.00376 (okundu) | KS-94: 20000'e kadar on bir monoid; her boşluk bir indirgenemez, her indirgenemez bir boşluk; makalenin iki modüler önermesi ve örnekleri yeniden üretildi |
| Sonlu cisim üzerinde monik polinomlar | indirgenemez polinomlar; sayıları Gauss'un formülü | klasik | KS-86 (25 satır) |
| Bir reel üreteç kümesinin bütün çarpımları | sistemin indirgenemezleri; bunlar sistemin kurulduğu listeyle aynı olmak zorunda değil | Beurling sistemleri; Ruzsa, arXiv:2311.11127 (okundu) | KS-95 |

Boşluğun indirgenemez olduğu ve indirgenemezin asal olmak zorunda olmadığı, bu deponun makalesinde zaten var (`iki-lif.md`, 2. bölüm, aynı örnekle: 441 = 9·49 = 21·21). KS-94'ün eklediği, yayımlanmış teoremlerle on bir monoid üzerinde yapılan karşılaştırma.

Çarpım tablosunun açıkça gösterdiği iki şey:

- **Tam sayı olarak bileşik olmak tablo için görünmez.** 1, 5, 9, 13, … monoidinde 9, 21 ve 49 boşluktur: çarpanları 3 ve 7 dizide yok. 8000'e kadar bu monoidin asal olan 499, tam sayı olarak bileşik olan 503 boşluğu var ve bozulma altında iki tür birbirinden ayırt edilemiyor (KS-94). On bir monoidin dördünde bütün boşluklar bileşik tam sayı.
- **Tablo, yazılan üreteçleri değil indirgenemezleri veriyor.** √5 ve tek asallarla üretilen sistemde 5, sıfır toleransta örtülü: 5 = √5·√5 (KS-95; rastlantıyla bulundu).

## 3. Kesin eşitlik: tam sayılar yalıtık

Tam sayıların adımını 1'den 1 + η'ya çevirin ve kesin okuyun. η ne kadar küçük olursa olsun resim başka bir resim: η = 1/1000'de bir ailenin her elemanı boşluk, bir başkasında 1997 elemanın biri dışında hepsi; η = 0'da ise 303 asal (KS-79). Kesin okumada asallar, yakın dizilerin boşluklarının limiti değil ve türeve benzer hiçbir şey yok.

## 4. Toleransla: üç yasa

Bir bileşik n = M·N, M·N çarpımı üstüne düştüğü için örtülüdür. Diziyi bozun; çarpım bir miktar ıskalar. Bileşik, çarpanlamaları üzerinden en küçük ıskalama ε içinde kaldıkça örtülü kalır. Aşağıdaki her şey bu cümlenin birinci mertebeden açılımı.

### 4.1 Rastgele bozulma: dayanıklılık, toleransın uzun kenara oranı

Her elemanı bağımsız olarak en çok δ kadar oynatın. n = M·N için çarpım yaklaşık N·e_M + M·e_N − e_n kadar ıskalar. Bir bileşik, denemelerin yarısında örtülü olmaktan şu değerde çıkar:

  **δ ≈ 2ε / w(n)**,  w(n) = n'nin, **kenarları dizide olan** kareye en yakın dikdörtgeninin uzun kenarı (kare için kenarın iki katı).

| | 2000'e kadar tam sayılar (KS-80) | 1, 5, 9, … 8000'e kadar (KS-94) | 4, 10, 16, … 12000'e kadar (KS-94) |
|---|---|---|---|
| δ·w/ε 1 ile 4 arasında | %80,5 | %99,3 | %99,1 |
| δ·w/ε ortancası | 2,73 | 2,10 | 2,15 |
| 1/w ile sıra korelasyonu | 0,951 | 0,986 | 0,988 |

- Dikdörtgen dizinin kendi dikdörtgeni. 1, 5, 9, … monoidinde 165 yalnızca 5·33'tür, çünkü 11·15'in iki kenarı da dizinin dışında. İki dikdörtgenin farklı olduğu 255 elemanda dizinin dikdörtgeni %98,8'inde doğru ölçeği veriyor, tam sayılarınki %19,6'sında.
- Çarpanlaması çok olan sayı daha uzun dayanıyor: sabit, tek çarpanlamada yaklaşık 2,1'den dört çarpanlamada yaklaşık 3,2'ye çıkıyor.
- Boşluklar boşluk kalıyor: her indirgenemez, her δ'da denemelerin %15'inden azında örtülü.
- Tam sayılar için bu, bileşikleri sıralıyor: bir asalın iki katından (en az dayanıklı) kareye yakın çok çarpanlaması olan sayılara. 1000 ile 2000 arasında en dayanıklılar 1680, 1008, 1080, 1260, 1440; oradaki en dayanıklı on sayının yedisi, σ(n)/n'si en büyük on sayı arasında (KS-83).

### 4.2 Germe: yazılabilen bir ıskalama

a, a + b, a + 2b, … dizisinin b adımını b(1 + η) yapın. n = M·N için çarpım, eşini şu kadar ıskalar:

  **η·[(1 + η)(M − a)(N − a) − a(a − 1)]**.

Bu kural üç monoidde sınanan her elemanda doğru durumu verdi, iki rastlantısal örtülme dışında (KS-94); 2'den başlayan tam sayılarda ise bileşiklerin %94,7'sinde ya da daha fazlasında (KS-79; orada rastlantılar daha sık).

- **Bir çarpanlama ilk eleman a'yı kullanıyorsa ıskalama, n'nin büyüklüğü ne olursa olsun a(a − 1)·|η|.** 2'den başlayan tam sayılarda her çift sayı 2 çarpı bir şeydir: |η| 3·10⁻³'e kadar hiçbir çift bileşik boşluğa dönmedi (KS-79).
- **Periyodik bir monoid bir anda düşüyor.** a, b'yi bölüyorsa yayımlanmış teorem, indirgenebilirlerin tam olarak a² mod ab'ye denk elemanlar olduğunu söylüyor; her biri a çarpı bir eleman. 7, 49, 91, … dizisinde 60000'e kadarki 204 indirgenebilirin hepsi ε/42 eşiğinin 0,8 katına kadar örtülü, 1,5 katından itibaren hiçbiri değil.
- **Periyodik olmayan soyuluyor.** 1, 5, 9, … dizisinde böyle bir çarpanlama yok, ıskalama yaklaşık η·n ve indirgenebilirlerin yarısından fazlası η = 3·10⁻⁶'da gitmiş.

Yani toleransla, bozulmamış diziye yaklaşım türeve *benziyor*: her bileşik, çarpanlamalarından okunabilen bir adımda ayrılıyor.

### 4.3 Reel sistemler: tam sayıları özel kılan aralıklar

Reel üreteçler ve bunların bütün çarpımlarını alın. Her bileşik kesin olarak örtülü; dolayısıyla toleranslı okumanın tek hatası, bir üretecin bir bileşiğe ε kadar yakın düşüp bileşik okunması.

| Tolerans | Yanlış okunan üreteçler | 1 − exp(−2ε·ρ) |
|---|---|---|
| 0,003 | %0,58 | %0,57 |
| 0,01 | %1,93 | %1,88 |
| 0,03 | %5,50 | %5,53 |
| 0,1 | %17,44 | %17,26 |

(Her p asalı için üreteç p + u, |u| ≤ 0,3; beş sistem, 1,5·10⁵ ile 3·10⁵ arasında 60 745 üreteç; ρ bileşiklerin yoğunluğu. KS-95.)

- **Elemanlar arası aralıkların alttan sınırlı olduğu yerde hiçbir şey yanlış okunmuyor.** Bu tam sayılar için de, reel n^1,5 sistemi için de geçerli.
- **Tek bir asalı değiştirmek bunu kaybetmeye yetiyor.** 2 yerine 2,105 konunca elemanlar arası en küçük aralık 4·10⁶'ya kadar 5·10⁻⁷'ye iniyor (Ruzsa'nın teoreminin gerektirdiği gibi) ve ε = 0,01'de asalların %0,9'u yanlış okunuyor.
- **Tam sayılara doğru** (2 yerine 2 + h): 0,03/h'nin altında hiçbir şey yanlış okunmuyor; ilk hata 0,2/h ile 2/h arasında geliyor; çok ötesinde tam orana ulaşılıyor ve bu oran h ile küçülmüyor.

Hangi sistemlerin aralıklarının alttan sınırlı olduğu çalışılmış bir soru (Lagarias; Ruzsa). Bu tanım için, üreteçlerin kesin geri okunup okunamayacağına karar veren özellik bu. Asalların bunda bir payı yok.

## 5. Tanımın vermedikleri

- **Boşlukların nerede olduğuna dair bir önerme yok.** Denenen her bozulmada boşluklar, yerinden oynatılmış sayılar gibi hareket ediyor. Asallar için bir formül hedefine dokunulmadı.
- **Sıfırlarla tanıma özgü bir bağ yok.** Weil formu asalların kaydırılmasına doğrusal tepki veriyor (KS-73, KS-82); bu formun bir özelliği ve tek asal için 2021'de yayımlanmış.
- **Hipotez yalnızca boşluklar üzerine yeniden kurulamıyor.** Reel üreteçli sistemler için bu Beurling'in kuramı: her sistemin kendi zeta fonksiyonu var ve hipotezin karşılığı bazı sistemlerde tutuyor, bazılarında tutmuyor. Toleransla kesin okunabilirlik (bölüm 4.3), sıfırların yerinden ayrı bir özellik: 2'yi bir reel sayıyla değiştirmek sıfırları yerinde bırakıyor ama okunabilirliği bozuyor. Bkz. `audit/prior-art-2026-12-16.md`, E bölümü (İngilizce).
- *Yorum:* tanımın eklediği ikinci bir eksen. Klasik tanım bir sayının bileşik olup olmadığını söyler; toleranslı tablo ne kadar sağlam biçimde bileşik olduğunu ve hangi dizide olduğunu söyler.

## 6. Bilinenler ve bulunamayanlar

| Madde | Durum |
|---|---|
| Çarpmaya kapalı bir tam sayı dizisinin boşlukları | Biliniyor: aritmetik kongrüans monoidlerinin indirgenemezleri. KS-94'ün ilk kolu bir yeniden üretim. |
| Sonlu cisim üzerinde boşlukların sayısı | Biliniyor (Gauss). |
| Tam sayılar için w(n) | En dengeli çarpanlamanın uzun kenarı kayıtlı bir dizi (OEIS A033677; aramanın bildirdiği, ben açmadım); belli bir aralıkta böleni olan tam sayılar klasik bir konu (Ford 2008, yalnızca arama özetinde görüldü). |
| Reel çarpımsal sistemlerde alttan sınırlı aralıklar | Soru olarak biliniyor: Lagarias 1999 (okunmadı), Ruzsa 2023 (okundu). |
| Rastgele bozulmada dayanıklılık δ ≈ 2ε/w; dikdörtgenin dizinin içinde olması | Bulunamadı. |
| Germe altında ıskalama formülü; periyodik monoidlerin tek eşikte düşmesi | Bulunamadı. Her biri birkaç satırlık cebir. |
| Reel bir sistemde yanlış okuma oranı 1 − exp(−2ερ) | Bulunamadı. Aralık sorusunun kısa bir sonucu. |

"Bulunamadı": bir günlük ilk aramada (`audit/prior-art-2026-12-16.md`) ve KS-94 ile KS-95'ten önce yapılan aramalarda bulunamadı demek. Kongrüans monoidleri üzerine Baginski–Chapman derlemesi okunmadı.

## 7. Bunun ağırlığı ne kadar

- Dört koşunun dördü de önceden kayıtlı; protokoller, kod ve sonuçlar `audit/` ve `code/` altında.
- 25 öngörünün 23'ü tuttu. Bu göründüğünden azdır: neredeyse hepsi bir ıskalamanın tek bir birinci mertebe tahmininden çıkıyor ve KS-94'te sekizinin sekizi tuttu. Bunlar bir akıl yürütmeyi sınıyor.
- Tutmayan ikisi (KS-95) kurulum hatalarıydı: karesi tam sayı olan bir üreteç, √5, protokolün kendi yazdığı bir varsayıma aykırı olarak seçildi; bir sınır da tahminin tam kenarına kondu. KS-80'de iki öngörü kıl payı tuttu (%80'e karşı %80,5; 0,95'e karşı 0,951).
- Protokolün, kodun ve bu notun yazarı aynı; her öngörünün hakemi, eşikleri önceden sabitlenmiş deterministik bir betikti.

## 8. Açık kalanlar

- Çarpmaya kapalı, tam sayılardan oluşmayan ve aralıkları hem alttan hem üstten sınırlı bir reel sistem: Lagarias böyle bir sistemin var olup olmadığını sormuş, Ruzsa olmadığını öne sürüyor. Bu tanım için anlamı şu olurdu: tam sayılar, sonlu sayıda değişiklik dışında, üreteçleri toleransla kesin geri okunabilen tek yoğun sistemdir.
- 2 sabiti ve çarpanlama sayısıyla büyümesi: bir formül uydurulmadı.
- Çarpmaya kapalı olmayan ve kapalı bir diziye yakın da olmayan diziler: hiçbir şey koşulmadı.
