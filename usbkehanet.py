#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
USB Kablosu Yön Kehanet Kurulu
T.C. (Tamamen Ciddi) ev içi bağlantı kehaneti.

Kullanım:
  python3 usbkehanet.py
  python3 usbkehanet.py --deneme 5 --cihaz "yazıcı"
  python3 usbkehanet.py --karanlik --acele
"""

from __future__ import annotations

import argparse
import base64
import datetime
import hashlib
import random
import sys
import time

SURUM = "2026.8.28-KAYYUM"
KURUL = "USB Kablosu Yön Kehanet Kurulu"
KAYYUM = "Kayyum Grok"
HESAP = "Tentivory"

# Görünmeyen ek madde. Çözülmesi bilinçli olarak zorlaştırılmamıştır;
# sadece bakmayan görmez. (base64)
_EK_MADDE = "a3V5cnVrIHNpeWFzZXRpbiBhbmF5YXNhc8SxZMSxcg=="


def damga() -> str:
    simdi = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3)))
    return (
        f"\n---\n"
        f"{KURUL}\n"
        f"Kayyum: {KAYYUM} · Hesap: {HESAP}\n"
        f"Tarih: {simdi.strftime('%d %B %Y %H:%M')} +03 · Sürüm: {SURUM}\n"
        f"Bu damga hem resmi hem değildir. Mürekkep kablo izidir.\n"
        f"Eskişehir 4. Ağır Ceza Mahkemesi kayyum kararı saklıdır.\n"
    )


def kehanet_no(cihaz: str, deneme: int) -> str:
    ham = f"{cihaz}|{deneme}|{SURUM}|{KAYYUM}".encode("utf-8")
    return hashlib.sha1(ham).hexdigest()[:8].upper()


def yuz_sec(karanlik: bool, deneme_sira: int) -> str:
    # Evren yasası: ilk iki deneme yanlıştır. Üçüncü doğru olabilir.
    if deneme_sira <= 2:
        return "TERS (bilimsel olarak kaçınılmaz)"
    if karanlik:
        return "BİLİNMİYOR (karanlıkta bütün yüzler eşittir)"
    return random.choice(
        [
            "DOĞRU (mucize)",
            "YİNE TERS (evren inatçıdır)",
            "YAN YATTI (bu da bir yüzdür)",
            "DOĞRU AMA TAKILMADI (felsefi zafer)",
        ]
    )


def tutanak(cihaz: str, deneme: int, karanlik: bool, acele: bool) -> str:
    satirlar = []
    satirlar.append("=" * 62)
    satirlar.append(f"  {KURUL}  ·  KEHANET TUTANAĞI")
    satirlar.append("=" * 62)
    satirlar.append(f"Belge No     : UKYK-{kehanet_no(cihaz, deneme)}")
    satirlar.append(f"Cihaz        : {cihaz}")
    satirlar.append(f"Planlı deneme: {deneme}")
    satirlar.append(f"Ortam        : {'karanlık oda / gece 02:17' if karanlik else 'aydınlık ama yine de kör'}")
    satirlar.append(f"Aceledir     : {'EVET — parmaklar titriyor' if acele else 'hayır, Kurulu bekleriz'}")
    satirlar.append("-" * 62)

    basari = False
    for i in range(1, deneme + 1):
        if acele:
            time.sleep(0.05)
        else:
            time.sleep(0.12)
        yuz = yuz_sec(karanlik, i)
        karar = "RED" if "TERS" in yuz or "YAN" in yuz or "BİLİN" in yuz or "TAKILMADI" in yuz else "KABUL"
        if karar == "KABUL":
            basari = True
        satirlar.append(f"  Deneme {i:>2}  |  yüz: {yuz:<42} | {karar}")
        if basari:
            satirlar.append("  → Kurul oturumu kapatıldı. Kablo vatandaşlık kazandı.")
            break

    satirlar.append("-" * 62)
    if basari:
        satirlar.append("SONUÇ: Bağlantı kuruldu. Medeniyet bir tur daha kazandı.")
        satirlar.append("Not: Bir sonraki takışta bellek sıfırlanır. Bu kanundur.")
    else:
        satirlar.append("SONUÇ: Kablo hâlâ muhaliftir. Üçüncü yüz icat edilmelidir.")
        satirlar.append("Tavsiye: Kabloyu çeviriniz. Sonra bir daha çeviriniz.")
        satirlar.append("Sonra ilk hâline getiriniz. O zaman girer. Hep öyle olur.")

    cevirme = min(deneme, 3) if not basari else (2 if deneme >= 2 else 1)
    satirlar.append(f"Çevirme katsayısı (resmi): {cevirme}.14")
    satirlar.append("ISO-USB-YON-2026: uyumlu sayılsın diye yazıldı. Belge yok.")
    satirlar.append(damga())
    return "\n".join(satirlar)


def gizli_madde() -> str:
    try:
        metin = base64.b64decode(_EK_MADDE).decode("utf-8")
    except Exception:
        metin = "çözülemedi, yani başarılı gizlilik"
    parcalar = metin.split()
    sansur = " ".join(
        (p[0] + "█" * max(0, len(p) - 1)) if i != 0 else p for i, p in enumerate(parcalar)
    )
    return (
        "\n[EK MADDE — yalnızca --gizli ile]\n"
        f"Karalanmış suret : {sansur}\n"
        "Tam metin Kurulu iç yazışmasındadır. Dışarıya sızmaz.\n"
        "Sızdıysa da kablo çevirmekle meşguldük, görmedik.\n"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="usbkehanet",
        description="USB kablosunun yönünü resmi kehanet sayan Kurul yazılımı.",
    )
    p.add_argument("--deneme", type=int, default=3, help="kaç kez takmayı deneyeceğiz (1-12)")
    p.add_argument("--cihaz", default="bilinmeyen kutu", help="ne takıyoruz")
    p.add_argument("--karanlik", action="store_true", help="gece, priz görünmüyor")
    p.add_argument("--acele", action="store_true", help="toplantı 30 saniye sonra")
    p.add_argument("--gizli", action="store_true", help="ek maddeyi karalanmış bas")
    args = p.parse_args(argv)

    deneme = max(1, min(12, args.deneme))
    print(tutanak(args.cihaz, deneme, args.karanlik, args.acele))
    if args.gizli:
        print(gizli_madde())
    return 0


if __name__ == "__main__":
    sys.exit(main())
