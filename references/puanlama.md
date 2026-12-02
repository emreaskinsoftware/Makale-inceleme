# Puanlama

Puan izlenimle verilmez; yalnızca bulgulardan, her turda aynı formülle hesaplanır. Böylece turlar karşılaştırılabilir. Hesap `scripts/puan_hesapla.py` ile yapılır.

## Bulgu önemi

| Önem | Tanım | Örnek |
|---|---|---|
| **Kritik** | Sonucu geçersiz kılabilecek ya da ret sebebi olabilecek hata | Yanlış sayı üzerine kurulu ana iddia, veri sızıntısı, var olmayan kaynak, karşılığı olmayan katkı iddiası |
| **Önemli** | Hakemin mutlaka düzeltilmesini isteyeceği hata | Eksik yöntem bilgisi, tutarsız tablo değeri, eksik baseline, yanlış iç gönderme |
| **Küçük** | Anlamı değiştirmeyen hata | Yazım, noktalama, biçim |

## Formül

Makale 100 puanla başlar. Her bulgu, önemine ve ait olduğu kuralın ağırlığına göre puan düşürür.

**Bulgu başına düşüş:**

```
önem değeri × kural ağırlığı
```

| Önem | Değer | Bilimsel çekirdekte (×3) | Doğruluk/tutarlılıkta (×2) | Biçim/dilde (×1) |
|---|---|---|---|---|
| Kritik | 4 | −12 | −8 | −4 |
| Önemli | 1,5 | −4,5 | −3 | −1,5 |
| Küçük | 0,25 | −0,75 | −0,5 | −0,25 |

- Genel puan 0'ın altına inmez.
- "Uygulanamaz" kurallar hesaba katılmaz.
- "Doğrulanamadı" maddeleri puan düşürmez; raporda ayrıca listelenir.

**Ağırlıklar:**

| Grup | Ağırlık | Kurallar |
|---|---|---|
| Bilimsel çekirdek | ×3 | K5, K6, K7, K8, K10 |
| Doğruluk ve tutarlılık | ×2 | K1, K2, K3, K11, K13, K15 |
| Biçim ve dil | ×1 | K4, K9, K12, K14 |

**Genel puan (100 üzerinden):**

```
100 − Σ(önem değeri × kural ağırlığı)
```

## Öneri

| Genel puan | Öneri |
|---|---|
| 85 ve üzeri | Gönderime hazır / küçük düzeltme |
| 70–84 | Küçük revizyon |
| 50–69 | Büyük revizyon |
| 50'nin altı | Gönderime hazır değil |

**Zorunlu alt sınır:** Bilimsel çekirdek kurallarından (K5, K6, K7, K8, K10) herhangi birinde Kritik bir bulgu varsa, puan ne olursa olsun öneri en az "Büyük revizyon" olur.

## Betik girdisi (`bulgular.json`)

```json
{
  "makale": "Makale başlığı",
  "tur": 1,
  "uygulanamaz": ["K14"],
  "bulgular": [
    {"kod": "K1-01", "onem": "kritik"},
    {"kod": "K4-01", "onem": "kucuk"}
  ]
}
```

- `kod`: Kural kodu ve sıra numarası. Betik kuralı `K1-01` gibi kodun ön ekinden okur.
- `onem`: `kritik`, `onemli` veya `kucuk` (Türkçe karakterli yazım da kabul edilir).
- Bulgu objesine `konum`, `sorun` gibi ek alanlar konulabilir; betik bunları yok sayar.
- Revizyon turunda yalnızca **hâlâ açık olan** ve **yeni** bulgular listeye girer; düzeltilen bulgular çıkarılır.

## Çalıştırma

```bash
python3 scripts/puan_hesapla.py bulgular.json
python3 scripts/puan_hesapla.py bulgular.json --onceki 62.4   # revizyon turu
python3 scripts/puan_hesapla.py bulgular.json --json          # makine okunur çıktı
```
