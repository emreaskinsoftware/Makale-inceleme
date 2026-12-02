#!/usr/bin/env python3
"""Makale inceleme puan hesaplayıcı.

Bulgular JSON dosyasından kural bazında puan düşüşlerini, genel puanı (100 üzerinden)
ve öneriyi hesaplar. Yalnızca Python standart kütüphanesini kullanır.

Kullanım:
    python3 puan_hesapla.py bulgular.json
    python3 puan_hesapla.py bulgular.json --onceki 62.4
    python3 puan_hesapla.py bulgular.json --json
"""

import argparse
import json
import re
import sys

KURALLAR = {
    "K1": "Tablo–metin sayı tutarlılığı",
    "K2": "Şekil başlığı–içerik uyumu",
    "K3": "Atıf doğruluğu",
    "K4": "Yazım ve noktalama",
    "K5": "Sayı–iddia tutarlılığı",
    "K6": "Özgünlük iddiası",
    "K7": "Yöntem doğruluğu ve tarifi",
    "K8": "Bilimsellik",
    "K9": "Akademik dil",
    "K10": "Veri sızıntısı ve değerlendirme",
    "K11": "Denklem ve notasyon",
    "K12": "İç çapraz referanslar",
    "K13": "Literatürün yeterliliği",
    "K14": "Hedef dergi uyumu",
    "K15": "Başlık–özet–sonuç uyumu",
}

# Yeni kural eklenirse buraya ağırlığıyla birlikte eklenir.
AGIRLIKLAR = {
    "K5": 3, "K6": 3, "K7": 3, "K8": 3, "K10": 3,
    "K1": 2, "K2": 2, "K3": 2, "K11": 2, "K13": 2, "K15": 2,
    "K4": 1, "K9": 1, "K12": 1, "K14": 1,
}

CEKIRDEK = {"K5", "K6", "K7", "K8", "K10"}

DUSUS = {"kritik": 4.0, "onemli": 1.5, "kucuk": 0.25}

ONEM_ESLEME = {
    "kritik": "kritik",
    "onemli": "onemli", "önemli": "onemli",
    "kucuk": "kucuk", "küçük": "kucuk",
}


def onem_normalle(deger):
    anahtar = str(deger).strip().lower()
    if anahtar not in ONEM_ESLEME:
        raise ValueError(f"Bilinmeyen önem: {deger!r} (kritik / onemli / kucuk olmalı)")
    return ONEM_ESLEME[anahtar]


def kural_kodu(bulgu_kodu):
    eslesme = re.match(r"^(K\d+)", str(bulgu_kodu).strip().upper())
    if not eslesme:
        raise ValueError(f"Geçersiz bulgu kodu: {bulgu_kodu!r} (ör. K1-01)")
    return eslesme.group(1)


def oneri(puan, cekirdek_kritik):
    if puan >= 85:
        metin = "Gönderime hazır / küçük düzeltme"
    elif puan >= 70:
        metin = "Küçük revizyon"
    elif puan >= 50:
        metin = "Büyük revizyon"
    else:
        metin = "Gönderime hazır değil"
    alt_sinir = False
    if cekirdek_kritik and puan >= 70:
        metin = "Büyük revizyon"
        alt_sinir = True
    return metin, alt_sinir


def hesapla(veri):
    uygulanamaz = {k.strip().upper() for k in veri.get("uygulanamaz", [])}
    sayac = {k: {"kritik": 0, "onemli": 0, "kucuk": 0} for k in AGIRLIKLAR}

    for bulgu in veri.get("bulgular", []):
        kural = kural_kodu(bulgu["kod"])
        if kural not in AGIRLIKLAR:
            raise ValueError(f"{kural} için ağırlık tanımlı değil; AGIRLIKLAR'a ekleyin.")
        if kural in uygulanamaz:
            raise ValueError(f"{kural} hem uygulanamaz hem bulgulu olamaz.")
        sayac[kural][onem_normalle(bulgu["onem"])] += 1

    satirlar = []
    toplam_dusus = 0.0
    for kural in sorted(AGIRLIKLAR, key=lambda k: int(k[1:])):
        s = sayac[kural]
        if kural in uygulanamaz:
            satirlar.append({"kural": kural, "ad": KURALLAR.get(kural, kural),
                             "durum": "Uygulanamaz", "dusus": None, **s})
            continue
        dusus = AGIRLIKLAR[kural] * sum(DUSUS[o] * n for o, n in s.items())
        toplam_dusus += dusus
        durum = "Uygun" if dusus == 0 else "Sorun var"
        satirlar.append({"kural": kural, "ad": KURALLAR.get(kural, kural),
                         "durum": durum, "dusus": round(dusus, 2), **s})

    genel = round(max(0.0, 100.0 - toplam_dusus), 1)
    cekirdek_kritik = any(sayac[k]["kritik"] > 0 for k in CEKIRDEK if k not in uygulanamaz)
    metin, alt_sinir = oneri(genel, cekirdek_kritik)

    toplam = {o: sum(sayac[k][o] for k in sayac) for o in DUSUS}
    return {
        "makale": veri.get("makale", ""),
        "tur": veri.get("tur", 1),
        "genel_puan": genel,
        "oneri": metin,
        "alt_sinir_uygulandi": alt_sinir,
        "toplam": toplam,
        "kurallar": satirlar,
    }


def yazdir(sonuc, onceki):
    print(f"Makale: {sonuc['makale'] or '-'}  |  Tur: {sonuc['tur']}")
    satir = f"Genel puan: {sonuc['genel_puan']}/100"
    if onceki is not None:
        fark = round(sonuc["genel_puan"] - onceki, 1)
        satir += f"  (önceki {onceki}, fark {fark:+})"
    print(satir)
    print(f"Öneri: {sonuc['oneri']}")
    if sonuc["alt_sinir_uygulandi"]:
        print("Not: Bilimsel çekirdek kuralında Kritik bulgu olduğu için öneri en az 'Büyük revizyon'.")
    t = sonuc["toplam"]
    print(f"Bulgular: {t['kritik']} kritik, {t['onemli']} önemli, {t['kucuk']} küçük\n")

    print("| Kod | Kural | Durum | Kritik | Önemli | Küçük | Düşüş |")
    print("|---|---|---|---|---|---|---|")
    for s in sonuc["kurallar"]:
        dusus = "-" if s["dusus"] is None else s["dusus"]
        print(f"| {s['kural']} | {s['ad']} | {s['durum']} | {s['kritik']} | "
              f"{s['onemli']} | {s['kucuk']} | {dusus} |")


def main():
    ayr = argparse.ArgumentParser(description="Makale inceleme puan hesaplayıcı")
    ayr.add_argument("dosya", help="bulgular.json yolu")
    ayr.add_argument("--onceki", type=float, default=None, help="Önceki turun genel puanı")
    ayr.add_argument("--json", action="store_true", help="Sonucu JSON olarak yazdır")
    arg = ayr.parse_args()

    try:
        with open(arg.dosya, encoding="utf-8") as f:
            veri = json.load(f)
        sonuc = hesapla(veri)
    except (OSError, ValueError, KeyError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        sys.exit(1)

    if arg.json:
        if arg.onceki is not None:
            sonuc["onceki_puan"] = arg.onceki
            sonuc["fark"] = round(sonuc["genel_puan"] - arg.onceki, 1)
        print(json.dumps(sonuc, ensure_ascii=False, indent=2))
    else:
        yazdir(sonuc, arg.onceki)


if __name__ == "__main__":
    main()
