# makale-inceleme

Akademik makaleleri sabit bir kural listesine bağlı kalarak hakem gözüyle inceleyen bir Claude skill'i.

**Çözdüğü sorun:** Bir makale incelenip yazara gönderiliyor, yazar düzeltiyor, ama ikinci okumada yeni eksikler çıkıyor. Bunun sebebi çoğunlukla her turda farklı şeylere bakılması. Bu skill her turda aynı 15 kuralı, makalenin tamamına, atlamadan uygular. Revizyon turunda önceki bulguları tek tek kapatır ve hangi sorunun ilk turda kaçırıldığını ayrıca gösterir.

## Ne üretir?

Her incelemede iki ayrı dosya üretir:

| Dosya | Kime | İçerik |
|---|---|---|
| **İç rapor** | İncelemeyi yapan kişiye | 100 üzerinden puan, öneri, kural bazında durum, tüm bulgular, doğrulanamayanlar, kapsam beyanı |
| **Yazar notu** | Yazara | En fazla bir sayfa, insan elinden çıkmış gibi; övgü yok, yalnızca hatalar ve düzeltme önerileri |

## Kurallar

| Grup | Kurallar |
|---|---|
| **Bilimsel çekirdek (×3)** | K5 Sayı–iddia tutarlılığı · K6 Özgünlük iddiası · K7 Yöntem doğruluğu ve tarifi · K8 Bilimsellik · K10 Veri sızıntısı ve değerlendirme hataları |
| **Doğruluk ve tutarlılık (×2)** | K1 Tablo–metin sayı tutarlılığı · K2 Şekil başlığı–içerik uyumu · K3 Atıf doğruluğu · K11 Denklem ve notasyon · K13 Literatürün yeterliliği · K15 Başlık–özet–sonuç uyumu |
| **Biçim ve dil (×1)** | K4 Yazım ve noktalama · K9 Akademik dil · K12 İç çapraz referanslar · K14 Hedef dergi uyumu |

Kuralların ayrıntısı [`references/kurallar.md`](references/kurallar.md), puanlama ise [`references/puanlama.md`](references/puanlama.md) dosyasındadır.

## Kurulum

**Claude (web / masaüstü):** Bu klasörü zip'leyip Ayarlar → Capabilities → Skills bölümünden yükleyin.

**Claude Code:**

```bash
git clone https://github.com/emreaskinsoftware/Makale-inceleme.git ~/.claude/skills/makale-inceleme
```

Proje düzeyinde kullanmak için `.claude/skills/makale-inceleme` altına kopyalayın.

## Kullanım

İlk inceleme:

> Bu makaleyi incele. Hedef dergi: JAIDA.

Revizyon kontrolü:

> Bu, aynı makalenin düzeltilmiş hâli. Önceki iç rapor ekte, revizyon kontrolü yap.

Atıf, özgünlük ve dergi kontrolleri için Claude'un web araması açık olmalıdır. Puan hesabı için Python 3 yeterlidir; ek paket gerekmez.

## Klasör yapısı

```
makale-inceleme/
├── SKILL.md                  # Skill'in ana talimatları
├── references/
│   ├── kurallar.md           # K1–K15 ayrıntılı kontrol listesi
│   └── puanlama.md           # Önem düzeyleri, formül, eşikler
├── templates/
│   ├── ic-rapor.md           # İç rapor şablonu
│   └── yazar-notu.md         # Yazar notu kılavuzu ve örnek
├── scripts/
│   └── puan_hesapla.py       # Bulgulardan puanı hesaplar
└── examples/
    └── bulgular-ornek.json   # Betik için örnek girdi
```

## Puan hesaplayıcıyı tek başına denemek

```bash
python3 scripts/puan_hesapla.py examples/bulgular-ornek.json
```

## Kural eklemek

1. `references/kurallar.md` dosyasına yeni kuralı K16 olarak ekleyin.
2. `scripts/puan_hesapla.py` içindeki `KURALLAR` ve `AGIRLIKLAR` sözlüklerine ekleyin.
3. `templates/ic-rapor.md` kural tablosuna bir satır ekleyin.

## Sınırlılıklar

- Skill bir ön inceleme aracıdır; son bilimsel karar incelemeyi yapan kişiye aittir.
- Kaynak doğrulama web aramasına dayanır. Bulunamayan kaynaklar "yok" değil, "doğrulanamadı" olarak işaretlenir.
- Taranmış (görüntü) PDF'lerde tablo ve şekil okuma hataları olabilir.

## Lisans

MIT — bkz. [LICENSE](LICENSE).
