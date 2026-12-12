# Kıyas üretimi: OK-01 madde 8, operatör basamağının toplama karşılığı (2026-12-12)

**Sorun.** Merdivenin operatör basamağında çarpma tarafının sorusu şu: özdeğerleri sıfırlar olan bir operatör var mı (Hilbert–Pólya)? Toplama tarafında bu sorunun karşılığı ne olurdu? Şu an tabloda bu hücrede "yok" yazıyor.

**Üretim bilgisi.**
- Kullanılan operatörler: O1, O2, O4, O7.
- Model: claude-opus-5-5; tohum: fresh.
- Çürütülmüş örüntüler: KS-24 (noktasal görünürlük ölçekle düşüyor) ve §8'in geometrik okuması.
- Kısıt (KS-22'den): sıfır operatörü GUE sınıfında, yani zaman tersinmesi simetrisi yok.
- Doğrulama aracı `kiyas_validate.py` bu kurulumda yok; sözleşme elle izlendi.

**Literatür taraması (2026-12-12, web).**
- Bryc–Dembo–Jiang, *Ann. Probab.* 34 (2006) 1–38, doi:10.1214/009117905000000495.
- Bender–Pollack (arXiv:0912.1702), Goldbach ve ikiz asal problemlerinin F_q[t] karşılıkları.
- Effinger–Hayes 1991, F_q[t]'de üçlü Goldbach (yalnız künye düzeyinde görüldü).

---

### U1. Λ ile toplamsal konvolüsyon operatörü — `[H-aday]` (O2, ters çevirme) — simetri adayı: tablonun aleyhine

**İddia.** Aranan karşılık zaten var ve iyi anlaşılmış:
- **Toplama tarafı:** ℤ/N üzerinde Λ ile toplamsal konvolüsyon operatörü T. Toplamsal karakterlerle köşegenleşir; özdeğerleri S(k/N) = Σ Λ(n) e(nk/N). Goldbach sayısı bu operatörün karesinden gelir: R = (T²δ)(n).
- **Çarpma tarafı:** aynı Λ ile Dirichlet konvolüsyonu. Çarpımsal karakterler n^{−s} ile köşegenleşir; "özdeğeri" −ζ′/ζ'dır ve tekillikleri sıfırlardadır.

Bu okumaya göre toplama hücresi boş değil, dolu (Vinogradov). Boş olan hücre çarpma tarafının kendisi.

**Sınanabilir öngörü.** N = 2²⁰ için:
- |S(k/N)| değerlerinin en büyük 20'si, paydası q ≤ 30 olan a/q kesirlerinin 1/N komşuluğunda bulunur;
- bunların her birinin büyüklüğü N·|μ(q)|/φ(q) değerine %5 içinde uyar (Ramanujan açılımı ve Siegel–Walfisz).

**İllet.** Aynı Λ, iki karakter ailesi. Hangi karakterle köşegenleştirildiğine göre spektrumun "yeri" değişiyor:
- toplamsal karakterlerde paydası küçük rasyoneller (majör yaylar), yani tekil seri;
- çarpımsal karakterlerde sıfırlar.

**Kırılma noktası.**
- T öz-eşlenik değil; özdeğerleri karmaşık ve sayısal.
- Hilbert–Pólya'nın istediği türden bir "spektrum = sıfırlar" denkliği vermiyor.
- Benzerlik konvolüsyon yapısında, özdeğerlerin anlamında değil.

**En ucuz çürütme.** Bir FFT hesabı. En büyük 20 değerden 3'ten fazlası q ≤ 30 dışında kalırsa ya da herhangi birinin oranı [0,95; 1,05] dışına düşerse öngörü çürür.

**Diğer alanlar.**
- **Hakem:** runtime.
- **Önceki literatür:** Hardy–Littlewood 1923, Ramanujan toplamları, Vinogradov 1937. Yenilik iddiası yok; yalnızca tablodaki yerini yeniden okuyor.
- **Kapasite kontrolü:** gerekmiyor.

### U2. Toplama lifinin Hankel matrisi ve rastgele Hankel kontrolü — `[H-aday]` (O1, kıyas)

**İddia.** M_{ab} = 1_{a+b asal}, 1 ≤ a, b ≤ n. Bu, toplama liflerinden kurulan gerçek simetrik (Hankel) bir matristir. Öngörü şu: açılmış (unfolded) yığın özdeğer aralıklarının dağılımı, Cramér modeliyle kurulmuş rastgele Hankel matrislerinden ayırt edilemez (KS uzaklığı farkı < 0,02). Aritmetik, Cramér modelinin ötesinde bir iz bırakmaz.

**İllet.**
- Operatör basamağı, toplama lifinin kendisinden kurulan bir operatöre taşınıyor.
- Gerçek simetri a ↔ b, bir "zaman tersinmesi" gibi davranıyor. Kaotik olsaydı GOE sınıfı beklenirdi; sıfırlar ise GUE sınıfındaydı (KS-22).

**Kırılma noktası.**
- Hankel yapısı genel bir rastgele matris yapısı değil. Spektral ölçüsü bile yarım daire değil (Bryc–Dembo–Jiang 2006).
- Bu yüzden karşılaştırma GOE ile değil, rastgele Hankel ile yapılmalı.

**En ucuz çürütme.**
- n = 4000.
- Kontrol kolu: aynı yoğunlukta (1/log) Cramér "asallarıyla" kurulmuş 20 Hankel matrisi.
- Asal Hankel matrisi kontrollerin 1.–99. yüzdelik bandının dışına çıkarsa öngörü çürür. Bu durumda aritmetik bir iz var demektir; bu sonuç da ilginç olur.

**Diğer alanlar.**
- **Kapasite kontrolü:** Cramér kontrol kolu aynı yoğunlukta ve aynı yapıda.
- **Hakem:** runtime.
- **Önceki literatür:** Bryc–Dembo–Jiang 2006 (spektral ölçü, aralık istatistiği değil). Asal Hankel matrisinin aralık istatistiğine dair bir kaynak bulunamadı.

### U3. Fonksiyon cisminde Goldbach'ın Frobenius operatörü — `[S]` (O7, alt katman)

**İddia.** F_q[t]'de Hilbert–Pólya operatörü var: H¹ üzerinde Frobenius. Toplama karşılığı, {f + g = h, f ve g indirgenemez} çeşitliliğinin kohomolojisi üzerindeki Frobenius olur. Goldbach sayısının hatası O(q^{n−1/2}) mertebesinde olmalı.

**İllet.** Weil–Deligne çerçevesinde hata terimleri Frobenius özdeğerlerinden gelir. Toplama tarafının operatörü, toplama lifinin çeşitliliğinde yaşar.

**Kırılma noktası.**
- Bender–Pollack büyük q için sonuç veriyor; sabit q durumu açık.
- "İndirgenemez" koşulu cebirsel bir çeşitlilik tanımlamıyor (Galois-teorik bir koşul).
- Kohomoloji yorumu bu yüzden doğrudan kurulamıyor.

**Neden [S].** Çeşitlilik tanımı kurulamadı. Hata ölçeği küçük bir F₃[t] hesabıyla sınanabilir, ama bu hesap operatörü değil yalnızca ölçeği sınar.

**Önceki literatür.** Bender–Pollack (arXiv:0912.1702), Effinger–Hayes 1991.

### U4. xp'nin doğrusallaşması p'dir — `[S]` (O4, limit) — U1 ile ortak illet

**İddia.**
- Berry–Keating'in H = xp operatörü genişlemeleri, yani çarpımsal grubu üretir.
- x = 1 + ηy alındığında birinci mertebede η·p'ye, yani ötelemelerin üretecine indirgenir. Bu, §5'teki doğrusallaşmanın operatör düzeyindeki biçimi.
- p, toplamsal karakterlerle köşegenleşir: U1'in sürekli hali.

**İllet.** Lie grubundan Lie cebirine geçiş (§5).

**Kırılma noktası.** Yalnızca 1'in yakınında, birinci mertebede geçerli. Simetri değil.

**Neden [S].** Sınanabilir, sayısal bir öngörü kurulamadı.

---

## Elenenler (G7)

| Fikir | Neden elendi |
|---|---|
| Çift operatörü H⊗1 − 1⊗H, spektrumu γ_i − γ_j | Önceki literatür: Montgomery 1973 ve Bogomolny–Keating 1996 bunu zaten çift korelasyonu olarak işliyor; KS-17 sınadı |
| "Özdeğerleri G(s) olan operatör" | AD2: G(s) bir spektrum değil, bir sayım; illet kurulamadı |
| Asallar üzerinde kuantum graf | AD2: yalnızca yüzeysel benzerlik |

## Çift geçişi (G13)

| Çift | İlişki |
|---|---|
| U1–U4 | Ortak illet (toplamsal karakterlerle köşegenleşme) |
| U1–U2 | Bağımsız |
| U2–U3 | Bağımsız |
| U1–U3 | Bağımsız (farklı alt katman) |

**Sonuç:** 4 tohum, 3 bağımsız bahis.

**Önerilen sıra:**
1. U1: bir FFT, en ucuz deney; tablonun aleyhine.
2. U2.
3. U3: önce tanım işi gerekiyor.
