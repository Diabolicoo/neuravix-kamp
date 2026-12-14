"""Görev 2 (Teslim): Trafik Işığı Rengi Tespiti."""

import cv2
import numpy as np

# İncelemek istediğiniz fotoğrafları veriler/ klasörüne koyun
FOTOGRAFLAR = [
    "veriler/kirmizi.jpg",
    "veriler/sari.jpg",
    "veriler/yesil.jpg",
]


def isik_rengi_bul(dosya_yolu):
    resim = cv2.imread(dosya_yolu)
    if resim is None:
        print(f"Hata: '{dosya_yolu}' bulunamadi! Lutfen dosyayi veriler/ klasorune koyun.")
        return

    # BGR görüntüyü HSV renk uzayına çevir
    hsv = cv2.cvtColor(resim, cv2.COLOR_BGR2HSV)

    # Kırmızı HSV'de iki aralıkta olduğu için iki maske çıkarıp birleştiriyoruz
    kirmizi1 = cv2.inRange(hsv, np.array([0, 120, 120]), np.array([10, 255, 255]))
    kirmizi2 = cv2.inRange(hsv, np.array([170, 120, 120]), np.array([179, 255, 255]))
    kirmizi_maske = cv2.bitwise_or(kirmizi1, kirmizi2)

    sari_maske = cv2.inRange(hsv, np.array([12, 120, 120]), np.array([35, 255, 255]))
    yesil_maske = cv2.inRange(hsv, np.array([38, 100, 120]), np.array([95, 255, 255]))

    # Her renk maskesine kaç beyaz piksel düştüğünü say
    sayilar = {
        "KIRMIZI": cv2.countNonZero(kirmizi_maske),
        "SARI": cv2.countNonZero(sari_maske),
        "YESIL": cv2.countNonZero(yesil_maske),
    }

    en_cok_renk = max(sayilar, key=sayilar.get)
    print(f"{dosya_yolu} -> {sayilar} => Tespit: {en_cok_renk}")


for yol in FOTOGRAFLAR:
    isik_rengi_bul(yol)
