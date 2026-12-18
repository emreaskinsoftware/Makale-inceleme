# Kurallar (K1–K15)

Her kural her incelemede, envanterdeki tüm öğelere uygulanır. Her kural için durum şunlardan biridir: **Uygun**, **Sorun var**, **Uygulanamaz**. Uygulanamaz için kısa bir gerekçe yazılır.

## Doğruluk ve tutarlılık

### K1 — Tablo–metin sayı tutarlılığı
- Tablodaki her sayıyı metinde geçtiği her yerle karşılaştır: özet, bulgular, tartışma, sonuç.
- Yuvarlama, birim ve yüzde/oran farkları da hata sayılır (0,873 ile %87,4 gibi).
- Tablo içindeki toplamları ve ortalamaları yeniden hesapla.

### K2 — Şekil başlığı–içerik uyumu
- Başlık, eksen etiketleri, lejant ve şekli anlatan metin aynı şeyi mi söylüyor?
- Şekil numarası ve metindeki göndermesi doğru mu?
- Metinde "şekilde görüldüğü gibi" denen eğilim şekilde gerçekten görülüyor mu?

### K3 — Atıf doğruluğu
- **(a) Eşleşme:** Metindeki her atıfın kaynakçada karşılığı var mı? Kaynakçadaki her girdi metinde atıflanmış mı?
- **(b) Varlık:** Kaynakçadaki eser gerçekten var mı? Başlık, yazar, yıl, dergi/konferans ve DOI'yi web aramasıyla doğrula. Yanlış yıl, yanlış dergi ve uydurma DOI ayrı bulgular olarak yazılır.
- **(c) İçerik:** Atfedilen iddia o kaynakta gerçekten var mı? En azından özet düzeyinde kontrol et.
- Bulunamayan kaynak "yok" diye değil, **"Doğrulanamadı"** diye yazılır; neyin arandığı belirtilir.

### K11 — Denklem ve notasyon tutarlılığı
- Her sembol ilk kullanımda tanımlanmış mı?
- Aynı sembol farklı yerlerde farklı anlamda kullanılmış mı?
- Formül, metinde anlatılan hesapla uyuşuyor mu? Boyutlar ve indisler tutarlı mı?

### K13 — Literatürün yeterliliği
- Alanın temel çalışmaları ve son 3–5 yılın önemli çalışmaları var mı?
- Karşılaştırılan yöntemler güncel mi?
- Eksik olan önemli çalışmalar künyesiyle önerilir.

### K15 — Başlık–özet–sonuç uyumu
- Başlık ve özet makalenin gerçekte yaptığını mı anlatıyor, yoksa daha fazlasını mı vaat ediyor?
- Sonuç bölümü girişte sorulan sorulara yanıt veriyor mu?

## Bilimsel çekirdek

### K5 — Sayı–iddia tutarlılığı
- Özetteki, katkılardaki ve sonuçtaki her iddianın bulgularda sayısal karşılığı var mı?
- İddia, sayının söylediğinden güçlü mü? ("önemli ölçüde artırdı" denip fark %0,3 ise, ya da anlamlılık testi yoksa.)

### K6 — Özgünlük iddiası
- "İlk kez", "özgün", "literatürde bulunmayan" denen her noktayı web/literatür aramasıyla sına.
- Benzer bir çalışma varsa künyesini ver.

### K7 — Yöntem doğruluğu ve tarifi
- Yöntem araştırma sorusuna uygun mu?
- Tekrarlanabilir mi? Veri kaynağı, ön işleme, eğitim/doğrulama/test bölmesi, hiperparametreler, metrikler, donanım ve rastgele tohum belirtilmiş mi?
- Tarif edilen yöntem ile sonuçlarda kullanıldığı anlaşılan yöntem aynı mı?
- Ölçülen her değişkenin (özellik, ölçüt, gösterge) işlemsel tanımı metinde verilmiş mi? Kod erişilebilirse, değişkenin adı kodda hesaplanan büyüklükle örtüşüyor mu? (Örneğin "edilgen çatı oranı" adıyla cümle başına geçmiş zaman ortacı sayısı raporlanmış olabilir.)

### K8 — Bilimsellik
- Hipotez veya araştırma sorusu açıkça yazılmış mı?
- Uygun bir karşılaştırma (baseline) var mı?
- İstatistiksel anlamlılık, tekrar sayısı ve varyans (ortalama ± std, güven aralığı) raporlanmış mı?
- Sınırlılıklar ve genellenebilirlik ele alınmış mı?
- Sonuç verinin ötesine taşınıyor mu?

### K10 — Veri sızıntısı ve değerlendirme hataları
- Test seti hiperparametre ayarında ya da model seçiminde kullanılmış mı?
- Çapraz doğrulamada veya ön işlemede sızıntı var mı? (Normalizasyon, aşırı örnekleme ya da özellik seçimi bölmeden önce yapılmış olabilir.)
- Aynı kişiye, belgeye veya zaman dilimine ait örnekler hem eğitimde hem testte mi?
- Baseline'lar eşit koşulda mı çalıştırılmış (aynı veri, aynı ayar bütçesi)?
- Metrik dengesiz veriye uygun mu? (Dengesiz veride yalnızca doğruluk raporlanmış olabilir.)

## Biçim ve dil

### K4 — Yazım ve noktalama
- Yazım, noktalama ve büyük-küçük harf hataları.
- Kısaltmalar ilk kullanımda açılmış mı?
- Aynı kavram için tutarlı bir terim kullanılmış mı?

### K9 — Akademik dil
- Gündelik ya da abartılı ifade, öznel sıfatlar ("mükemmel", "devrim niteliğinde").
- Birinci tekil şahıs kullanımı (derginin kuralına göre).
- Tutarsız zaman kipi.

### K12 — İç çapraz referanslar
- "Bölüm 3.2'de belirtildiği gibi", "Tablo 4'te görüldüğü üzere", "Denklem (5)" gibi her gönderme doğru yeri mi gösteriyor?
- Revizyondan sonra bölümler kaydığı için bu kural revizyon modunda özellikle dikkatli uygulanır.

### K14 — Hedef dergi uyumu
- Derginin yazar kılavuzunu web aramasıyla bul.
- Kelime ve sayfa sınırı, özet uzunluğu, anahtar kelime sayısı ve kaynak stili kontrol edilir.
- Zorunlu bölümler var mı: veri/kod erişilebilirliği, etik beyanı, çıkar çatışması, finansman, yazar katkıları.
- Hedef dergi bilinmiyorsa **Uygulanamaz**.
