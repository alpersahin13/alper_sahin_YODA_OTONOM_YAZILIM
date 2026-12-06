# 6. Haar Cascade ile yüz tespiti
import cv2

# OpenCV ile birlikte gelen hazır eğitilmiş yüz modelini yüklüyoruz
model_yolu = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
yuz_siniflandirici = cv2.CascadeClassifier(model_yolu)

goruntu = cv2.imread("ornek.jpg")
# Haar Cascade renk bilgisini kullanmaz, gri görüntüde daha hızlı çalışır
gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

# detectMultiScale parametreleri:
#  scaleFactor=1.1 -> görüntü her adımda %10 küçültülerek farklı boyuttaki yüzler aranır
#  minNeighbors=5  -> bir bölgenin yüz sayılması için en az 5 komşu tespit gerekir
#                     (büyütürsek yanlış tespit azalır ama bazı yüzler kaçabilir)
#  minSize=(30,30) -> bundan küçük bölgeler yüz sayılmaz
yuzler = yuz_siniflandirici.detectMultiScale(gri, scaleFactor=1.1,
                                              minNeighbors=5, minSize=(30, 30))
print("Bulunan yuz sayisi:", len(yuzler))

# Her yüz için (x, y, w, h) döner:
#  x, y -> yüzü çevreleyen kutunun SOL ÜST köşesi
#  w, h -> kutunun genişliği ve yüksekliği
for (x, y, w, h) in yuzler:
    print("x =", x, "y =", y, "genislik =", w, "yukseklik =", h)
    cv2.rectangle(goruntu, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(goruntu, "Yuz", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

cv2.imshow("Yuz Tespiti", goruntu)
cv2.waitKey(0)
cv2.destroyAllWindows()
