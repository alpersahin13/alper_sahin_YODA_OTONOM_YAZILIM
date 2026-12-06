# 2. Görüntünün yapısı
import cv2

goruntu = cv2.imread("ornek.jpg")

# shape -> (yükseklik, genişlik, kanal sayısı). Dikkat: önce yükseklik geliyor!
yukseklik, genislik, kanal = goruntu.shape
print("Yukseklik:", yukseklik, "Genislik:", genislik, "Kanal:", kanal)
print("Toplam piksel sayisi:", yukseklik * genislik)
print("Veri tipi:", goruntu.dtype)  # uint8 -> her değer 0-255 arası

# Görüntü aslında bir sayı tablosu, tek bir pikseli satır (y), sütun (x) ile okuyabiliriz
b, g, r = goruntu[100, 200]   # y=100, x=200 noktasındaki piksel
print("(x=200, y=100) pikseli -> B:", b, "G:", g, "R:", r)  # sıra BGR!

# Sol üstteki 3x3'lük bölgenin sadece mavi kanal değerleri
print("Sol ust 3x3 mavi kanal:\n", goruntu[0:3, 0:3, 0])

# BGR olduğunu görmek için: bir bölgeyi [255, 0, 0] yapalım.
# RGB olsaydı kırmızı olurdu ama OpenCV'de bu MAVİ demek.
goruntu[0:60, 0:60] = [255, 0, 0]
cv2.imshow("Sol ust kose mavi", goruntu)
cv2.waitKey(0)
cv2.destroyAllWindows()
