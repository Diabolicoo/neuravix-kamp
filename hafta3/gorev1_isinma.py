"""Görev 1: Isınma — Resim ve video üzerine çizim yapma."""

import cv2

RESIM_YOLU = "veriler/resim.jpg"
VIDEO_YOLU = "veriler/surus.mp4"

# --- 1. BÖLÜM: RESİM ÜZERİNE ÇİZİM ---
resim = cv2.imread(RESIM_YOLU)

if resim is None:
    print(f"Hata: '{RESIM_YOLU}' bulunamadi! Lutfen resmi veriler/ klasorune koyun.")
else:
    print("Resim boyutu (yukseklik, genislik, kanal):", resim.shape)

    # Dikdörtgen, çizgi, daire ve yazı çiz (OpenCV yazı için Türkçe özel harf desteklemez)
    cv2.rectangle(resim, (50, 80), (260, 240), (255, 0, 0), 3)
    cv2.line(resim, (50, 350), (450, 350), (0, 255, 0), 3)
    cv2.circle(resim, (380, 160), 45, (0, 0, 255), 3)
    cv2.putText(resim, "OpenCV Ilk Proje", (50, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imwrite("cizimli_resim.jpg", resim)
    print("Kaydedildi: cizimli_resim.jpg")

# --- 2. BÖLÜM: VİDEO ÜZERİNE ÇİZİM VE KARE NUMARASI ---
cap = cv2.VideoCapture(VIDEO_YOLU)

if not cap.isOpened():
    print(f"Hata: '{VIDEO_YOLU}' acilamadi! Lutfen videoyu veriler/ klasorune koyun.")
else:
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    genislik = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    yukseklik = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter("cizimli_video.mp4", fourcc, fps, (genislik, yukseklik))

    kare_no = 0
    while True:
        basarili, kare = cap.read()
        if not basarili:
            break

        kare_no += 1
        cv2.rectangle(kare, (50, 80), (260, 240), (255, 0, 0), 3)
        cv2.line(kare, (50, 350), (450, 350), (0, 255, 0), 3)
        cv2.circle(kare, (380, 160), 45, (0, 0, 255), 3)
        cv2.putText(kare, f"Kare: {kare_no}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

        out.write(kare)

    cap.release()
    out.release()
    print(f"Kaydedildi: cizimli_video.mp4 ({kare_no} kare)")
