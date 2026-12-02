---
name: makale-inceleme
description: Akademik makaleleri sabit 15 kurallık kontrol listesine (K1–K15) bağlı kalarak hakem gözüyle inceler; puanlı bir iç rapor ve yazara gönderilecek kısa bir not üretir. Yazarın düzelttiği sürümü önceki rapora göre kontrol eden revizyon modu vardır. Makale incelemesi, hakem raporu, peer review, manuscript review, revizyon kontrolü istendiğinde kullan.
license: MIT
---

# Makale İnceleme

Bu skill bir makaleyi her turda **aynı kurallarla, makalenin tamamına, atlamadan** uygular. Amaç, yazar düzelttikten sonra "yeni" eksiklerin çıkmasını önlemektir. Kural listesi sabittir; hiçbir kural sessizce atlanmaz.

Her inceleme iki ayrı dosya üretir:

1. **İç rapor:** İncelemeyi yapan kişi için. Tüm bulgular, puanlama ve kapsam beyanı.
2. **Yazar notu:** Yazara gönderilecek kısa metin. İnsan elinden çıkmış gibi, yalnızca hataları söyler.

## Dosyalar

| Dosya | Ne zaman okunur |
|---|---|
| `references/kurallar.md` | Her incelemede, kuralları uygulamadan önce |
| `references/puanlama.md` | Puan hesaplanmadan önce |
| `templates/ic-rapor.md` | İç rapor yazılırken |
| `templates/yazar-notu.md` | Yazar notu yazılırken |
| `scripts/puan_hesapla.py` | Puan hesaplanırken (elle hesaplama yapılmaz) |

## Başlarken

1. **Modu belirle.**
   - **İlk inceleme:** Elde yalnızca makale var.
   - **Revizyon kontrolü:** Önceki iç rapor ve yeni sürüm var (varsa yazarın yanıt mektubu da).
   - Belli değilse kullanıcıya sor.
2. **Hedef dergiyi sor.** Belirtilmemişse bir kez sor. Yanıt gelmezse K14 "Uygulanamaz" olur.
3. `references/kurallar.md` dosyasını oku.

## İlk inceleme

1. **Envanter çıkar (rapordan önce).** Makaleyi baştan sona oku ve şunları bir çalışma dosyasında listele:
   - tablolar ve şekiller (numara, başlık, sayfa)
   - metindeki tüm sayısal değerler ve geçtikleri yerler (sayı defteri)
   - denklemler ve semboller
   - iç göndermeler (bölüm, tablo, şekil, denklem)
   - atıflar ve kaynakça girdileri
   - iddialar ve katkı/özgünlük cümleleri
2. **Kuralları sırayla uygula.** K1'den K15'e her kuralı envanterdeki **tüm** öğelere uygula. Örnekleme yapma.
3. **Doğrulanamayanları ayır.** Bulunamayan ya da erişilemeyen bir kaynak için "yok" deme. "Doğrulanamadı" yaz ve neyi aradığını belirt. Emin olmadığın hiçbir şeyi sorun diye yazma.
4. **Bulguları JSON'a yaz ve puanla.** `references/puanlama.md`'deki biçimi kullan, ardından şunu çalıştır:
   `python3 scripts/puan_hesapla.py bulgular.json`
5. **İki dosyayı yaz.** Şablonlar: `templates/ic-rapor.md` ve `templates/yazar-notu.md`.

## Revizyon kontrolü

1. **Eski bulguları tek tek kapat.** Her bulgu için şunlardan birini yaz ve yeni sürümdeki yerini kanıt olarak göster: Düzeltildi / Kısmen düzeltildi / Düzeltilmedi / Düzeltme yeni sorun yarattı.
2. **Tüm kuralları baştan çalıştır.** Envanteri yeniden çıkar ve K1–K15'i sıfırdan uygula. Yalnızca değişen bölümlere bakma; düzeltmeler başka yerleri bozmuş olabilir. K12'ye (iç göndermeler) özellikle dikkat et.
3. **Yeni bulguları etiketle.**
   - **Revizyonla gelen:** eski sürümde yoktu.
   - **İlk turda kaçırılan:** eski sürümde de vardı.
4. **Kaçırılanlardan ders çıkar.** Kaçırılan her bulgu için hangi kuralın neden yakalayamadığını bir satırda yaz. Kuralı sıkılaştıracak bir ekleme öner; eklenip eklenmeyeceğine kullanıcı karar verir.
5. **Puanı yeniden hesapla.** Önceki puanı `--onceki` ile ver; betik farkı gösterir.

## Ton

- **İç rapor:** Yüreklendirici, ama abartılı övgü yok.
- **Yazar notu:** Övgü yok, yalnızca hatalar. Öneri dili kullanılır; sert ya da üstten bakan ifade yok.

## Çıktı

- İki dosya her zaman ayrı ayrı üretilir.
- Dil varsayılan olarak Türkçedir; kullanıcı isterse başka dilde yazılır.
- Kullanıcı format belirtmediyse ikisi de doküman olarak hazırlanır; PDF veya Word istenirse o formatta verilir.
- Kullanıcının mevcut dosyaları değiştirilmez; çıktılar her zaman yeni dosya olarak üretilir.

## Kural eklemek

Kullanıcı yeni kural eklerse:
1. Kuralı `references/kurallar.md`'ye K16, K17... diye ekle.
2. Puanlama grubunu kullanıcıya sor.
3. Grubu `scripts/puan_hesapla.py` içindeki `AGIRLIKLAR` sözlüğüne ekle.
