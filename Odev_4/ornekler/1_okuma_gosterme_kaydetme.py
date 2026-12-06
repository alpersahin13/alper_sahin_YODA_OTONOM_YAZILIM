# 1. Görüntü okuma, gösterme ve kaydetme
import cv2

# imread: dosyadaki görüntüyü okuyup bir NumPy dizisi olarak döndürür
goruntu = cv2.imread("ornek.jpg")

# Dosya bulunamazsa imread hata vermez, None döndürür. Bu yüzden kontrol ediyoruz
if goruntu is None:
    print("Hata: ornek.jpg okunamadi, dosya yolunu kontrol edin.")
    exit()

# imshow: görüntüyü verilen isimde bir pencerede gösterir
cv2.imshow("Orijinal Goruntu", goruntu)

# waitKey(0): bir tuşa basılana kadar bekler. 0 yerine 1000 yazsaydık 1 saniye beklerdi.
# waitKey olmazsa pencere açılıp hemen kapanır, görüntüyü göremeyiz.
cv2.waitKey(0)

# imwrite: görüntüyü diske kaydeder. Dosya uzantısına göre formatı kendisi seçer (.png, .jpg)
cv2.imwrite("kopya.png", goruntu)
print("Goruntu kopya.png olarak kaydedildi.")

# destroyAllWindows: açık olan bütün OpenCV pencerelerini kapatır
cv2.destroyAllWindows()
