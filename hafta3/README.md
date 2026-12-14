# NeuraVix 3. Hafta: NumPy ve OpenCV Temelleri (İlk Proje)

Bu klasör, 3. hafta görevleri için sade ve başlangıç dostu Python kodlarını içerir.

## Klasör Yapısı

```text
hafta3/
├── veriler/                  # Fotoğraf ve videoları elle buraya koyun
├── gorev1_isinma.py          # Görev 1: Resim ve video üzerine çizim + kare numarası
├── gorev2_trafik_isigi.py    # Görev 2 (Teslim): Trafik ışığı rengini bulma
├── gorev3_serit_tespiti.py   # Görev 3 (Teslim): Videoda şerit tespiti (seritli_video.mp4)
├── bonus1_trackbar.py        # Bonus 1: Kaydırıcı ile canlı Canny eşik ayarı
└── bonus2_kus_bakisi.py      # Bonus 2: Yolu kuş bakışı gösterme
```

## Adım 1: Verileri Elle Klasöre Koyun

İndirdiğiniz veya çektiğiniz fotoğraf ve videoları aşağıdaki isimlerle `veriler/` klasörünün içine kopyalayın (isimler farklıysa ilgili `.py` dosyasının en üstündeki dosya adını değiştirebilirsiniz):

- `veriler/resim.jpg` → Görev 1 için fotoğraf
- `veriler/kirmizi.jpg` → Görev 2 için kırmızı trafik ışığı fotoğrafı
- `veriler/sari.jpg` → Görev 2 için sarı trafik ışığı fotoğrafı
- `veriler/yesil.jpg` → Görev 2 için yeşil trafik ışığı fotoğrafı
- `veriler/surus.mp4` → Görev 1 ve Görev 3 için sürüş videosu
- `veriler/bonus1_resim.jpg` → Bonus 1 için fotoğraf
- `veriler/bonus2_surus.mp4` → Bonus 2 için sürüş videosu

## Adım 2: Kodları Çalıştırın

```powershell
# Görev 1: Isınma (cizimli_resim.jpg ve cizimli_video.mp4 üretir)
.\.venv\Scripts\python.exe gorev1_isinma.py

# Görev 2 (Teslim): Trafik ışığı rengi
.\.venv\Scripts\python.exe gorev2_trafik_isigi.py

# Görev 3 (Teslim Videosu): Şerit tespiti (seritli_video.mp4 üretir)
.\.venv\Scripts\python.exe gorev3_serit_tespiti.py

# Bonus 1: Canlı kaydırıcı penceresi (çıkmak için 'q' tuşuna basın)
.\.venv\Scripts\python.exe bonus1_trackbar.py

# Bonus 2: Kuş bakışı perspektif (kus_bakisi_video.mp4 üretir)
.\.venv\Scripts\python.exe bonus2_kus_bakisi.py
```

*(Eğer kendi `neuravix` conda ortamınızı kullanıyorsanız `.\.venv\Scripts\python.exe` yerine `conda activate neuravix` sonrası `python` yazabilirsiniz.)*
