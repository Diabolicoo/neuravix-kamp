"""Bonus 2: Perspektif Dönüşümü ile Kuş Bakışı Yol Görünümü."""

import cv2
import numpy as np

VIDEO_YOLU = "veriler/bonus2_surus.mp4"
CIKTI_YOLU = "kus_bakisi_video.mp4"

cap = cv2.VideoCapture(VIDEO_YOLU)

if not cap.isOpened():
    print(f"Hata: '{VIDEO_YOLU}' acilamadi! Lutfen videoyu veriler/ klasorune koyun.")
else:
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(CIKTI_YOLU, fourcc, fps, (w, h))

    # Yol üzerindeki 4 yamuk köşe [sol_ust, sag_ust, sag_alt, sol_alt] (np.float32 olmalı)
    kaynak = np.float32([[0.43 * w, 0.63 * h], [0.58 * w, 0.63 * h], [0.89 * w, 0.96 * h], [0.15 * w, 0.96 * h]])
    hedef = np.float32([[0.22 * w, 0], [0.78 * w, 0], [0.78 * w, h], [0.22 * w, h]])

    matris = cv2.getPerspectiveTransform(kaynak, hedef)

    kare_no = 0
    while True:
        basarili, kare = cap.read()
        if not basarili:
            break

        kare_no += 1
        kus_bakisi = cv2.warpPerspective(kare, matris, (w, h))
        out.write(kus_bakisi)

    cap.release()
    out.release()
    print(f"Kaydedildi: {CIKTI_YOLU} ({kare_no} kare)")
