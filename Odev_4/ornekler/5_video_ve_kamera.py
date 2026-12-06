# 5. Video ve kamera
import cv2

# 0 -> bilgisayarın varsayılan kamerası. Video dosyası için: cv2.VideoCapture("video.mp4")
kamera = cv2.VideoCapture(0)

# Kamera açılamadıysa programı çökertmek yerine mesaj verip çıkıyoruz
if not kamera.isOpened():
    print("Hata: Kamera acilamadi.")
    exit()

while True:
    # read() iki değer döndürür: okuma başarılı mı (True/False) ve kare (frame)
    basarili, kare = kamera.read()

    # Video bittiğinde veya kamera koptuğunda basarili False olur
    if not basarili:
        print("Kare okunamadi, cikiliyor.")
        break

    # Kareyi griye çevirip ikisini de gösterelim
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Kamera", kare)
    cv2.imshow("Kamera - Gri", gri)

    # waitKey(1): her karede 1 ms tuş bekler. q'ya basılırsa döngüden çık
    # & 0xFF bazı sistemlerde dönen değerin sadece son 8 bitini almak için
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# İş bitince kamerayı serbest bırak, yoksa başka program kamerayı kullanamaz
kamera.release()
cv2.destroyAllWindows()
