# Kıyas üretimi: Hilbert–Pólya hücresi (2026-12-12)

**Sorun.** Merdivenin operatör basamağında çarpma tarafı boş: özdeğerleri sıfırlar olan öz-eşlenik bir operatör bilinmiyor. KS-26'da toplama tarafının operatörü (Λ ile toplamsal konvolüsyon) klasik çıktı. Simetrik soru şu: çarpma tarafı için iki lif dilinden test edilebilir bir aday çıkar mı?

**Uyarı.** Bu, matematiğin en eski açık programlarından biri. Burada amaç onu çözmek değil. Amaç, küçük ve sınanabilir tohumlar üretmek ve mevcut programların tabloda nereye oturduğunu görmek.

**Üretim koşulları.**
- Operatörler: O1, O2, O4, O7.
- Ana model: claude-opus-5-5. Tohum: fresh.
- Çürütülmüş örüntüler:
  - KS-27: saf yoldan kurulan simetrik matris Poisson çıktı.
  - KS-24: noktasal görünürlük ölçek büyüdükçe düşüyor.
  - KS-20: genlikten β okumak bu aralıkta zayıf.
- Doğrulama aracı (validator) yok; sözleşme elle izlendi.

**Literatür taraması (web, 2026-12-12).**
- Connes, *Selecta Math.* 1999 (arXiv:math/9811068).
- Bender–Brody–Müller, *PRL* 118 (2017) 130201 (arXiv:1608.03679); Bellissard'ın eleştirisi arXiv:1704.02644.
- Connes–Consani, "The Scaling Hamiltonian" (arXiv:1910.14368).
- Redheffer matrisi: det = M(n); RH ⇔ det = O(n^{1/2+ε}). Vaughan'ın özdeğer sonuçları ikincil kaynaktan görüldü.
- Nyman 1950 ve Beurling 1955: genişlemelerle (dilation) verilen RH kriteri.

---

### H1. Λ ile Dirichlet konvolüsyonunun simetrikleştirilmiş sonlu kesiti `[H-aday]`

O2, KS-26'nın tersi. Bahis ezber tahmine karşı.

**İddia.** D_{ij} = Λ(j/i) (i | j ise), 1 ≤ i, j ≤ n = 4000. Simetrik parça G = (D + Dᵀ)/2 alınıyor. KS-27'deki ezber tahmine (base rate) göre, G'nin yığın özdeğer aralıkları Poisson'dur (⟨r̃⟩ ≈ 0,39), GUE değildir (0,60). G'yi saf yoldan simetrikleştirmek sıfırların sınıfını vermez.

**İllet.** KS-26'nın çarpma ikizi. Aynı Λ ile aynı yapı, ama bu kez bölünebilirlik kafesi üzerinde.

**Kırılma noktası.** Sonlu kesit Dirichlet serisinin analitik yapısını, yani sıfırları kaybeder. Sıfırlar sonsuz limitte ortaya çıkar.

**En ucuz çürütme.** KS-27'nin boru hattı kullanılır. Kontrol kolu: Λ yerine aynı yoğunlukta Cramér ağırlıkları (20 matris).
- ⟨r̃⟩ > 0,50 çıkarsa ya da kontrollerin aralığı dışına düşerse ezber tahmin çürür. Bu ilginç bir sonuç olur.

**Hakem.** runtime.

**Önceki literatür.** Redheffer 1977; Vaughan (özdeğerler); OBEB matrisleri (Smith 1876; Lindqvist–Seip 1998 — bu ikisi doğrulanmadı).

**AD6.** Bu çizgideki iki deneme (KS-27 ve bu) ezber tahmine göre "Poisson" bekliyor.

### H2. Asal sinyalin kaydırma operatörü `[H-aday]`

O4/O7, KS-20 ile KS-21'den.

**İddia.** u = log x üzerinde, y(u) = (ψ(e^u) − e^u)e^{−u/2} sinyalinin örnekleri kullanılıyor. Bu örneklerin Hankel kalemi (matrix pencil), y'nin ötelemelerinin gerdiği uzay üzerindeki kaydırma operatörünün sonlu bir modelini verir. Özdeğerleri λ_k = e^{(β_k − 1/2 + iγ_k)Δu}. Öngörü (10⁷'ye kadar, 2¹⁴ örnek, model mertebesi 40):
- γ̂_k, k ≤ 5 için 0,02 içinde doğru;
- β̂_k = 1/2 + log|λ_k|/Δu, k ≤ 3 için [0,4; 0,6] içinde;
- eklenen β = 0,6 dalgası 0,6 ± 0,05 olarak geri bulunur.

**İllet.**
- Açık formüle göre y(u), e^{(β − 1/2 + iγ)u} üstellerinin toplamıdır.
- Üsteller kaydırma operatörünün özfonksiyonlarıdır.
- Kaydırmanın üniter olması, |λ| = 1 olması demektir. Bu da her k için β = ½ demektir.
- Yani RH, "asal sinyalinin kaydırma operatörü üniterdir" diye okunabilir. Bu, Nyman–Beurling'in genişleme kriterinin ruhuna yakın.

**Kırılma noktası.**
- Sonlu sayıda üstel, sonsuz sayıda sıfırın kesilmesidir. Kesilen sıfırlar gürültü gibi davranır.
- Operatör veriden kuruluyor; sıfırları bilmeden inşa edilmiş bir Hilbert–Pólya operatörü değildir.

**En ucuz çürütme.** Tek bir SVD ve özdeğer hesabı.
- γ hatası 0,02'yi aşarsa ya da eklenen dalga geri bulunamazsa ölçüm aracı geçersizdir.
- β için KS-20 (dört pencere) ile karşılaştırılır.

**Hakem.** runtime.

**Önceki literatür.** Prony 1795; matrix pencil (Hua–Sarkar 1990, doğrulanmadı); Nyman 1950, Beurling 1955 (kavramsal); Connes 1999 (spektral gerçekleştirme).

**Ayrım testi.** Aynı veride KS-20'nin pencere-genlik yöntemiyle yarıştırılır. β çözünürlüğünü iyileştirmezse H2 bir "ölçüm aracı" olarak değersizdir.

### H3. Adel sınıf uzayı = iki lifin buluştuğu yer `[S]`

O1.

**İddia.** Connes'un spektral gerçekleştirmesi A_ℚ/ℚ* üzerinde yaşar: toplamsal bir nesne (adeller) çarpımsal bir grupla (ℚ*) bölünüyor. İki lif dilinde bu, tek bir uzayda iki lifin birden olduğu ilk bilinen yerdir. Sıfırlar orada soğurma spektrumu olarak çıkar. Connes'a göre RH, iz formülünün geçerliliğine denktir.

**İllet.** Toplamsal karakterler (KS-26'nın tarafı) ile çarpımsal karakterler (sıfırların tarafı) aynı uzayda.

**Kırılma noktası.** Uzay değişmeli değil (noncommutative). "Boyut" ve "pozitiflik" §7'deki anlamıyla henüz yok; zor kısım tam olarak bu.

**Neden [S].** Ucuz bir test tasarlanamadı. Değeri, makalenin §7 ve §8 bölümlerine bir "nerede durulduğu" cümlesi eklemek.

### H4. Fonksiyon cismindeki Hilbert–Pólya ve "ikinci boyut" `[S]`

O7.

**İddia.** F_q üzerindeki bir C eğrisi için operatör var: H¹ üzerinde Frobenius. Öz-eşlenikliğin karşılığı Weil pozitifliğidir ve bu pozitiflik C × C yüzeyinden gelir.

**Bağlantı.** KS-25'in "her seferde tek asal" sonucuyla aynı eksik tabana işaret ediyor.

**Neden [S].** Yeni bir sınama yok; bilinen bir sonucu yeniden konumlandırıyor.

---

## Elenenler (G7)

| Fikir | Neden elendi |
|---|---|
| xp'nin bir düzenlemesi (Sierra, Bender–Brody–Müller) | Literatürde zaten işgal edilmiş. BBM'nin analitik kısmına eleştiri var (Bellissard) |
| Redheffer matrisinin özdeğerlerinden sıfır çıkarmak | Literatürde işgal edilmiş (Vaughan): önemsiz olmayan özdeğerler log n mertebesinde, sıfırlarla eşleşmiyor |
| "Asal sayılar üzerinde kuantum bilardo" | AD2, yalnızca yüzeysel benzerlik |
| Goldbach operatörünün karesinin özdeğerleri | KS-26'yla aynı nesne; yeni bilgi yok |

## Çift geçişi (G13)

| Çift | İlişki |
|---|---|
| H1–H2 | Bağımsız (farklı nesneler) |
| H2–H3 | Ortak illet: üstellerle köşegenleşme ve iz formülü |
| H3–H4 | Ortak illet: eksik taban |

**Sonuç:** 4 tohum, 3 bağımsız bahis.

**Önerilen sıra.** Önce H2: ucuz, bir ölçüm aracı ve KS-20'yle doğrudan yarışıyor. Sonra H1: ezber tahminin bir kez daha sınanması.
