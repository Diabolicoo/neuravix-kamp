"""Bonus 1: Trackbar (Kaydırıcı) ile Canlı Canny Eşik Ayarlama."""

import cv2

RESIM_YOLU = "veriler/bonus1_resim.jpg"


def bos(_):
    pass


resim = cv2.imread(RESIM_YOLU)

if resim is None:
    print(f"Hata: '{RESIM_YOLU}' bulunamadi! Lutfen resmi veriler/ klasorune koyun.")
else:
    gri = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)

    cv2.namedWindow("Canny Ayari")
    cv2.createTrackbar("Alt Esik", "Canny Ayari", 50, 255, bos)
    cv2.createTrackbar("Ust Esik", "Canny Ayari", 150, 255, bos)

    print("Kaydiricilari deneyin. Cikmak icin 'q' tusuna basin.")
    while True:
        alt = cv2.getTrackbarPos("Alt Esik", "Canny Ayari")
        ust = cv2.getTrackbarPos("Ust Esik", "Canny Ayari")

        kenarlar = cv2.Canny(bulanik, alt, ust)
        cv2.imshow("Canny Ayari", kenarlar)

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    cv2.destroyAllWindows()
