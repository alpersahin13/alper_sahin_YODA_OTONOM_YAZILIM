# 3. Temel dönüşümler: gri tonlama, yeniden boyutlandırma, kırpma, çevirme
import cv2

goruntu = cv2.imread("ornek.jpg")

# cvtColor ile BGR'den gri tonlamaya. Sonuç tek kanallıdır (shape'te 3. değer yok)
gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)
print("Gri goruntu shape:", gri.shape)

# resize: (genişlik, yükseklik) sırasıyla verilir. shape'in tersi, dikkat!
kucuk = cv2.resize(goruntu, (256, 256))
# Oranla küçültmek için fx, fy de kullanılabilir
yarim = cv2.resize(goruntu, None, fx=0.5, fy=0.5)
print("Kucuk:", kucuk.shape, "Yarim:", yarim.shape)

# Kırpma için ayrı fonksiyon yok, dizi dilimleme yapılır: [y1:y2, x1:x2]
kirpilmis = goruntu[50:250, 150:350]

# flip: 1 -> yatay (ayna), 0 -> dikey (baş aşağı), -1 -> ikisi birden
yatay = cv2.flip(goruntu, 1)
dikey = cv2.flip(goruntu, 0)

cv2.imshow("Gri", gri)
cv2.imshow("Kirpilmis", kirpilmis)
cv2.imshow("Yatay cevrilmis", yatay)
cv2.imshow("Dikey cevrilmis", dikey)
cv2.waitKey(0)
cv2.destroyAllWindows()
