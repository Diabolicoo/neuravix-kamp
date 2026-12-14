"""Görev 3 (Teslim Videosu): Klasik Yöntemle Şerit Tespiti."""

import cv2
import numpy as np

VIDEO_YOLU = "veriler/surus.mp4"
CIKTI_YOLU = "seritli_video.mp4"

cap = cv2.VideoCapture(VIDEO_YOLU)

if not cap.isOpened():
    print(f"Hata: '{VIDEO_YOLU}' acilamadi! Lutfen videoyu veriler/ klasorune koyun.")
else:
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(CIKTI_YOLU, fourcc, fps, (w, h))

    # Yolun bulunduğu yamuk ilgi bölgesi (ROI) köşeleri
    yamuk = np.array(
        [[(int(0.10 * w), h), (int(0.45 * w), int(0.60 * h)), (int(0.56 * w), int(0.60 * h)), (int(0.94 * w), h)]],
        dtype=np.int32,
    )

    kare_no = 0
    while True:
        basarili, kare = cap.read()
        if not basarili:
            break

        kare_no += 1

        # 1. Griye çevir, bulanıklaştır ve kenarları bul
        gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
        bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
        kenarlar = cv2.Canny(bulanik, 50, 150)

        # 2. Yamuk bölgeyi maskele
        maske = np.zeros_like(kenarlar)
        cv2.fillPoly(maske, yamuk, 255)
        maskeli = cv2.bitwise_and(kenarlar, maske)

        # 3. Çizgileri bul ve doğrudan orijinal kareye yeşil çizgi çiz
        cizgiler = cv2.HoughLinesP(maskeli, 1, np.pi / 180, threshold=25, minLineLength=25, maxLineGap=120)
        if cizgiler is not None:
            for x1, y1, x2, y2 in cizgiler.reshape(-1, 4):
                # Yatay gürültü çizgilerini eğimle ele
                if x2 != x1 and abs((y2 - y1) / (x2 - x1)) > 0.4:
                    cv2.line(kare, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 4)

        out.write(kare)

    cap.release()
    out.release()
    print(f"Kaydedildi: {CIKTI_YOLU} ({kare_no} kare)")
