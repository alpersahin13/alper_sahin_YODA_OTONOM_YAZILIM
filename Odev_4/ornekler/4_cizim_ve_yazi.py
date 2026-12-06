# 4. Çizim ve yazı
import cv2
import numpy as np

# 400x600 boyutunda siyah bir tuval (yükseklik=400, genişlik=600, 3 kanal)
tuval = np.zeros((400, 600, 3), dtype=np.uint8)

# Koordinat sistemi: (0,0) sol üst köşe, x sağa doğru, y AŞAĞI doğru artar.
# Renkler BGR: (255,0,0) mavi, (0,255,0) yeşil, (0,0,255) kırmızı

# line(görüntü, başlangıç, bitiş, renk, kalınlık)
cv2.line(tuval, (0, 0), (600, 400), (255, 0, 0), 3)

# rectangle(görüntü, sol_üst, sağ_alt, renk, kalınlık)
cv2.rectangle(tuval, (50, 50), (250, 200), (0, 255, 0), 2)

# circle(görüntü, merkez, yarıçap, renk, kalınlık). Kalınlık -1 -> içi dolu
cv2.circle(tuval, (450, 120), 60, (0, 0, 255), -1)

# putText(görüntü, yazı, sol_alt_köşe, font, boyut, renk, kalınlık)
# Not: putText Türkçe karakter (ş, ğ, ı...) desteklemez
cv2.putText(tuval, "YODA Otonom", (150, 330),
            cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 2)

# Koordinat sistemini göstermek için orijine bir etiket
cv2.putText(tuval, "(0,0)", (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

cv2.imshow("Cizim", tuval)
cv2.waitKey(0)
cv2.destroyAllWindows()
