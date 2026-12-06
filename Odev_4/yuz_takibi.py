"""
YODA Otonom Araç Yazılım - Ödev 4
Yüz Takibi Uygulaması

Kameradan (veya bir video dosyasından) alınan her karede yüz tespiti yapar,
en büyük yüzü takip eder ve ekrana şu bilgileri yazar:
  - Sol üst : yüzün merkez koordinatı
  - Sağ üst : yüzün kaç saniyedir görüldüğü
  - Sol alt : FPS (bonus)
Ayrıca son 60 merkez noktası çizgilerle birleştirilerek hareket izi çizilir (bonus).

Kullanım:
    python yuz_takibi.py                -> varsayılan kamera (0)
    python yuz_takibi.py 1              -> 1 numaralı kamera
    python yuz_takibi.py video.mp4      -> video dosyası
Çıkmak için 'q' tuşuna basın.
"""

import sys
import time
from collections import deque

import cv2

# ---------------------------------------------------------------------------
# Ayarlar
# ---------------------------------------------------------------------------
PENCERE_ADI = "YODA - Yuz Takibi"
IZ_UZUNLUGU = 60                 # hareket izinde saklanacak merkez noktası sayısı

# Renkler (OpenCV'de sıra BGR)
YESIL = (0, 255, 0)
KIRMIZI = (0, 0, 255)
SARI = (0, 255, 255)
BEYAZ = (255, 255, 255)
SIYAH = (0, 0, 0)
MAVI = (255, 0, 0)

FONT = cv2.FONT_HERSHEY_SIMPLEX


# ---------------------------------------------------------------------------
# Hazırlık fonksiyonları
# ---------------------------------------------------------------------------
def kaynagi_belirle():
    """Komut satırı argümanına bakarak kamera numarasını veya video yolunu döndürür."""
    if len(sys.argv) < 2:
        return 0  # argüman yoksa varsayılan kamera
    arguman = sys.argv[1]
    # "0", "1" gibi bir sayı verildiyse kamera numarası, değilse dosya yolu kabul edilir
    return int(arguman) if arguman.isdigit() else arguman


def video_kaynagini_ac(kaynak):
    """Kamerayı veya video dosyasını açar. Açılamazsa None döndürür (program çökmez)."""
    video = cv2.VideoCapture(kaynak)
    if not video.isOpened():
        if isinstance(kaynak, int):
            print(f"Hata: {kaynak} numarali kamera acilamadi. "
                  "Kameranin bagli oldugundan ve baska bir programin kullanmadigindan emin olun.")
        else:
            print(f"Hata: '{kaynak}' video dosyasi acilamadi. Dosya yolunu kontrol edin.")
        return None
    return video


def yuz_siniflandiriciyi_yukle():
    """OpenCV ile gelen Haar Cascade yüz modelini yükler. Yüklenemezse None döndürür."""
    model_yolu = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    siniflandirici = cv2.CascadeClassifier(model_yolu)
    # Dosya bulunamazsa CascadeClassifier hata vermez ama boş kalır, kontrol etmek gerekir
    if siniflandirici.empty():
        print("Hata: Yuz tespit modeli yuklenemedi:", model_yolu)
        return None
    return siniflandirici


# ---------------------------------------------------------------------------
# Tespit ve hesaplama fonksiyonları
# ---------------------------------------------------------------------------
def yuzleri_tespit_et(kare, siniflandirici):
    """Karedeki tüm yüzleri (x, y, w, h) listesi olarak döndürür."""
    # Haar Cascade gri görüntüde çalışır
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    return siniflandirici.detectMultiScale(
        gri,
        scaleFactor=1.1,   # her adımda görüntüyü %10 küçülterek farklı boyutlarda ara
        minNeighbors=5,    # yanlış tespitleri azaltmak için en az 5 komşu onay
        minSize=(60, 60),  # çok küçük (uzaktaki/hatalı) tespitleri at
    )


def en_buyuk_yuzu_sec(yuzler):
    """Birden fazla yüz varsa alanı (w*h) en büyük olanı döndürür. Yüz yoksa None."""
    if len(yuzler) == 0:
        return None
    return max(yuzler, key=lambda yuz: yuz[2] * yuz[3])


def merkez_hesapla(yuz):
    """(x, y, w, h) kutusunun merkez noktasını döndürür."""
    x, y, w, h = yuz
    return (int(x + w // 2), int(y + h // 2))


def sureyi_guncelle(yuz_var_mi, baslangic_zamani):
    """
    Yüzün kaç saniyedir görüldüğünü takip eder.
    - Yüz ilk kez görüldüğünde sayaç başlar.
    - Yüz kaybolursa sayaç sıfırlanır (başlangıç zamanı None olur).
    Geriye (yeni_baslangic_zamani, gecen_sure) döndürür.
    """
    if not yuz_var_mi:
        return None, 0.0
    if baslangic_zamani is None:
        baslangic_zamani = time.time()
    return baslangic_zamani, time.time() - baslangic_zamani


def fps_hesapla(onceki_zaman):
    """İki kare arasındaki süreden FPS hesaplar. Geriye (fps, simdiki_zaman) döndürür."""
    simdiki_zaman = time.time()
    gecen = simdiki_zaman - onceki_zaman
    fps = 1.0 / gecen if gecen > 0 else 0.0
    return fps, simdiki_zaman


# ---------------------------------------------------------------------------
# Çizim fonksiyonları
# ---------------------------------------------------------------------------
def arka_planli_yazi(kare, yazi, konum, renk, olcek=0.7, kalinlik=2):
    """Okunabilirlik için yazının arkasına siyah bir kutu çizip yazıyı yazar."""
    (genislik, yukseklik), taban = cv2.getTextSize(yazi, FONT, olcek, kalinlik)
    x, y = konum
    cv2.rectangle(kare, (x - 5, y - yukseklik - 5), (x + genislik + 5, y + taban + 3), SIYAH, -1)
    cv2.putText(kare, yazi, (x, y), FONT, olcek, renk, kalinlik)


def yuzu_ciz(kare, yuz, merkez):
    """Yüzün etrafına dikdörtgen, merkezine nokta çizer."""
    x, y, w, h = yuz
    cv2.rectangle(kare, (x, y), (x + w, y + h), YESIL, 2)
    cv2.circle(kare, merkez, 5, KIRMIZI, -1)


def hareket_izini_ciz(kare, iz):
    """Son merkez noktalarını çizgilerle birleştirir. Eski noktalar daha ince çizilir."""
    for i in range(1, len(iz)):
        # Çizgi kalınlığı yeni noktalara doğru artsın (iz kuyruk gibi görünsün)
        kalinlik = max(1, int(4 * i / len(iz)))
        cv2.line(kare, iz[i - 1], iz[i], MAVI, kalinlik)


def bilgileri_yaz(kare, merkez, sure, fps):
    """Merkez koordinatını sol üste, süreyi sağ üste, FPS'i sol alta yazar."""
    kare_yuksekligi, kare_genisligi = kare.shape[:2]

    # Sol üst: merkez koordinatı
    if merkez is not None:
        merkez_yazisi = f"Merkez: ({merkez[0]}, {merkez[1]})"
    else:
        merkez_yazisi = "Yuz bulunamadi"
    arka_planli_yazi(kare, merkez_yazisi, (10, 30), YESIL if merkez else KIRMIZI)

    # Sağ üst: süre. Yazının genişliğini ölçüp sağ kenara yaslıyoruz
    sure_yazisi = f"Sure: {sure:.1f} sn"
    (yazi_genisligi, _), _ = cv2.getTextSize(sure_yazisi, FONT, 0.7, 2)
    arka_planli_yazi(kare, sure_yazisi, (kare_genisligi - yazi_genisligi - 15, 30), SARI)

    # Sol alt: FPS ve çıkış bilgisi
    arka_planli_yazi(kare, f"FPS: {fps:.1f}", (10, kare_yuksekligi - 15), BEYAZ, 0.6)
    arka_planli_yazi(kare, "Cikis: q", (kare_genisligi - 110, kare_yuksekligi - 15), BEYAZ, 0.6)


# ---------------------------------------------------------------------------
# Ana program
# ---------------------------------------------------------------------------
def kaynaklari_serbest_birak(video):
    """Kamerayı serbest bırakır ve tüm pencereleri kapatır."""
    if video is not None:
        video.release()
    cv2.destroyAllWindows()


def main():
    kaynak = kaynagi_belirle()
    video = video_kaynagini_ac(kaynak)
    siniflandirici = yuz_siniflandiriciyi_yukle()
    if video is None or siniflandirici is None:
        kaynaklari_serbest_birak(video)
        return

    baslangic_zamani = None                 # yüzün ilk görüldüğü an
    merkez_izi = deque(maxlen=IZ_UZUNLUGU)  # maxlen dolunca en eski nokta kendiliğinden silinir
    onceki_zaman = time.time()

    print("Yuz takibi basladi. Cikmak icin 'q' tusuna basin.")

    while True:
        basarili, kare = video.read()
        if not basarili:
            # Video dosyası bittiğinde ya da kamera bağlantısı koptuğunda buraya düşer
            print("Kare okunamadi (video bitti veya kamera baglantisi koptu).")
            break

        yuzler = yuzleri_tespit_et(kare, siniflandirici)
        takip_edilen_yuz = en_buyuk_yuzu_sec(yuzler)

        merkez = None
        if takip_edilen_yuz is not None:
            merkez = merkez_hesapla(takip_edilen_yuz)
            merkez_izi.append(merkez)
            yuzu_ciz(kare, takip_edilen_yuz, merkez)
        else:
            # Yüz kaybolunca eski iz yeni harekete bağlanmasın diye izi temizliyoruz
            merkez_izi.clear()

        baslangic_zamani, sure = sureyi_guncelle(merkez is not None, baslangic_zamani)
        fps, onceki_zaman = fps_hesapla(onceki_zaman)

        hareket_izini_ciz(kare, merkez_izi)
        bilgileri_yaz(kare, merkez, sure, fps)
        cv2.imshow(PENCERE_ADI, kare)

        # q tuşuna basılırsa döngüden çık
        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("Cikis yapiliyor...")
            break

    kaynaklari_serbest_birak(video)


if __name__ == "__main__":
    main()
