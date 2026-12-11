# Yöntem: yapay zekâ destekli keşif matematiğinde önkayıt — bir vaka çalışması

*Taslak, 2026-12-11. Bu depodaki çalışmanın matematiksel değil yöntemsel katkısını derleyen bir yazının iskeleti.*

> [English](../en/25-method-case-study.md)

## Neden

Deneysel matematikte (sayısal keşif, örüntü avı, OEIS tarzı gözlemler) bir sonucun "ilginç" görünmesi, onu bulmak için kaç şeyin denendiğine bağlıdır. Deneysel bilimlerin önkayıt pratiği tam bu soruna karşı geliştirildi: tahmin, eşik ve çürütme koşulu sonuç görülmeden yazılır. Yapay zekâ destekli araştırmada sorun büyüyor: deneme maliyeti neredeyse sıfır, anlatım ise akıcı. Bu depo, aynı disiplinin sayı kuramında keşif amaçlı bir çalışmaya uygulanmasının kaydı.

## Uygulanan pratikler

| Pratik | Nerede | Nasıl doğrulanır |
|---|---|---|
| Sonuç görülmeden kilitlenen tahmin, eşik ve çürütme koşulu | `audit/ksNN-protocol-*.md` | Protokolün hash'i sonuç JSON'unda |
| Ölçü aleti kapıları (gate): kapı geçmezse hedefler koşmaz | her protokolün başı | Sonuç JSON'unda `instrument_gate` |
| Bozuk kontroller: kırılması gereken bir kontrol | KS-12, 13, 14a/b, 16 | Rapor tablolarında |
| Kanıt düzeyleri [K]/[H]/[S] | bütün yazılar | `audit/tr/mizan-denetim.md` |
| Çürütmelerin saklanması | README "Çürütülen hipotezler"; 21, 22. yazılar | git geçmişi |
| Hash ile bağlanmış protokol ve betik | bütün KS sonuçları | `python -I code/hash_dogrula.py` |
| Fikir üretimi ile denetimin ayrılması | Kıyas tohumları (`docs/kiyas-seeds-*.yaml`), Mizan denetimi | tohum kayıtları [S] olarak kalır |
| Yayımlanmış iddiaların kaynak düzeyinde okunması | 11. yazı (Röntgen ile Lean arşivi) | satır atıfları |

## Kayıttaki olaylar

Yöntemin değeri, işler yolunda gitmediğinde görünür. Kayıtta altı olay var:

1. **Önkayıtlı bir iddia çürüdü (KS-13).** Eşik %90'dı, sonuç %86,4 çıktı. Eşik sonradan değiştirilmedi. Neden çürüdüğü (1/10 vekilinin küçük sayılarda fazla katı olması) yalnızca betimsel olarak yazıldı. Önkayıtta bu zayıflık zaten "kırılma noktası" olarak not edilmişti.
2. **Kontrol tasarımı hatalıydı ve öyle raporlandı (KS-14a).** Blok içi karıştırma kümülatif toplamı blok sınırlarında koruduğu için sinyali silemedi. Ana sonuç güçlü bir işaret olarak kaldı, ama protokole göre desteklenmiş sayılmadı ([H]). Sonraki deneyde (KS-16) kontrol bu ders gözetilerek kuruldu. KS-14c'de kontrol yeni bir önkayıtla düzgün kuruldu: görülmüş ve görülmemiş kısımlar protokolde ayrıldı, sonuç [K]'ya çıktı.
3. **Protokol koşmadan önce değiştirildi ve bu not edildi (KS-14a).** İlk taslaktaki kontrol yanlış nedenle başarısız olacaktı. Değişiklik ilk koşudan önce yapıldı ve protokole tarihli olarak yazıldı.
4. **Kapı ilk koşuda kaldı (KS-10).** Protokoldeki bir değer yanlıştı, alet doğruydu. Hedefler koşmadan önce tarihli bir ekle düzeltildi; başarısız koşu ayrı bir dosyada saklandı.
5. **Kayıt bütünlüğü sorunu bulundu ve düzeltildi.** Hash'ler iki farklı satır sonu biçimiyle alınmıştı; KS-05–08 kayıtları o güne kadar doğrulanamıyordu. İçerik ve kayıtlar değiştirilmeden düzeltildi (`.gitattributes`, doğrulama betiği).
6. **Literatür taraması iki fazla iddiayı düzeltti.** "κ ölçümü yeni olabilir" (Pasten 2022 aynı programı kurmuş) ve "Pasten türevleri hiç hesaplanmamış" (Laniewski–Müller 2026 beş üçlü için hesaplamış). İkincisi, notun beş sonucunun hepsi bağımsız olarak yeniden üretilerek doğrulandı.

## Sonuç tablosu (KS-05–16)

| Sonuç türü | Deneyler |
|---|---|
| Önkayıtlı hedefler tuttu | KS-05, 06, 07, 08, 09, 11, 12, 14b, 15 |
| Beklenen negatif sonuç tuttu | KS-16 (Tohum 4 ile aynı) |
| Kapı ilk koşuda kaldı, düzeltme sonrası tuttu | KS-10 |
| Önkayıtlı iddia çürüdü | KS-13 |
| Ana hedef tuttu, kontrol işlemedi; kontrol yeniden önkayıtla düzgün kuruldu ve tuttu | KS-14a → KS-14c |

Temmuz turundaki dört tohumdan üçü negatif sonuç verdi (01, 04–07. yazılar).

## Yapay zekâ ile çalışmaya özgü dersler

- **Akıcılık ≠ kanıt.** Model iyi kurulmuş bir anlatıyı hızla üretiyor. "Bu yeni olabilir" türü cümleler, literatür taraması yapılana kadar [S] sayılmalı. Bu kayıtta iki kez yanlış çıktı.
- **Kontrol tasarımı, modelin en zayıf yanı olabilir.** KS-14a'daki hata incelikliydi ama elementerdi. Kontrolün gerçekten neyi bozduğu, koşmadan önce ayrıca sorgulanmalı.
- **Ucuz deneme, önkayıdı daha gerekli kılıyor.** Bir deneyi yazıp koşturmak dakikalar sürüyor. Eşiği sonuçtan sonra ayarlamanın cazibesi de aynı oranda artıyor.
- **İnsan araştırmacının rolü yön vermek.** Bu çalışmadaki soruların (radikaller, mutlak shtuka, tablo türevi, r → 1 limiti) hepsi insan araştırmacıdan geldi. Model türetmeleri, kodu ve denetimi yaptı.

## Sınırlar

- Tek bir çalışma, tek bir araştırmacı, tek bir model ailesi.
- Önkayıtlar aynı oturumda, sonuçtan dakikalar önce yazıldı. Zaman damgaları ve hash'ler bağlamayı gösteriyor, ama dış bir önkayıt sunucusu kullanılmadı.
- Hakem sınıfı çoğunlukla `runtime` (deterministik hesap). Bağımsız bir insan hakem yok.

## Yazıya dönüştürmek için sonraki adımlar

- İlgili literatür: deneysel matematik (Borwein–Bailey), bilimde önkayıt (Nosek vd.), yapay zekâ ile matematik (Lean, otomatik ispat; Alpöge duyuruları). Bu taslakta taranmadı.
- Olay tablosunu bir zaman çizelgesine dönüştürmek (git geçmişinden).
- Uygun yayın yerleri: deneysel matematik dergileri ya da arXiv math.HO.
