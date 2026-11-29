"""
4_banka_hesap_yonetimi.py - Banka Hesap Yönetim Sistemi

Birden fazla banka hesabını yöneten menülü bir program.
- Hesap açma, para yatırma, para çekme, bakiye görüntüleme, işlem geçmişi
- Bonus: Hesaplar hesaplar.json dosyasına kaydedilir ve program
  yeniden açıldığında bu dosyadan yüklenir.
- Bonus: İki hesap arasında para transferi

Çalıştırma:  python 4_banka_hesap_yonetimi.py
"""

import json
import os
from datetime import datetime

PROGRAM_KLASORU = os.path.dirname(os.path.abspath(__file__))
KAYIT_DOSYASI = os.path.join(PROGRAM_KLASORU, "hesaplar.json")
ILK_HESAP_NUMARASI = 1001


class BankaHatasi(Exception):
    """Programa özel hatalar için kendi hata sınıfımız.
    Kullanıcıya gösterilecek anlaşılır mesajı taşır."""
    pass


class Hesap:
    """Tek bir banka hesabını temsil eder."""

    def __init__(self, sahip_adi, hesap_no, bakiye=0.0, gecmis=None):
        self.sahip_adi = sahip_adi
        self.hesap_no = hesap_no
        self.bakiye = bakiye
        # Varsayılan değer olarak doğrudan [] yazmak tüm nesnelerin aynı listeyi
        # paylaşmasına yol açar, bu yüzden None kullanıp burada yeni liste oluşturuyoruz.
        self.gecmis = gecmis if gecmis is not None else []

    def _islem_kaydet(self, islem_turu, tutar):
        """Her işlemi tür, tutar ve işlem sonrası bakiye ile geçmişe ekler."""
        self.gecmis.append({
            "tarih": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
            "tur": islem_turu,
            "tutar": tutar,
            "bakiye": self.bakiye,
        })

    @staticmethod
    def _tutari_kontrol_et(tutar):
        if tutar <= 0:
            raise BankaHatasi("Tutar sıfırdan büyük olmalıdır.")

    def para_yatir(self, tutar, islem_turu="Para yatırma"):
        self._tutari_kontrol_et(tutar)
        # Kuruş hesaplarında küsurat birikmesin diye 2 basamağa yuvarlıyoruz.
        self.bakiye = round(self.bakiye + tutar, 2)
        self._islem_kaydet(islem_turu, tutar)

    def para_cek(self, tutar, islem_turu="Para çekme"):
        self._tutari_kontrol_et(tutar)
        if tutar > self.bakiye:
            raise BankaHatasi(
                f"Yetersiz bakiye. Mevcut bakiye: {self.bakiye:.2f} TL, "
                f"çekilmek istenen: {tutar:.2f} TL")
        self.bakiye = round(self.bakiye - tutar, 2)
        self._islem_kaydet(islem_turu, tutar)

    def bakiye_goruntule(self):
        print(f"Hesap No: {self.hesap_no} | Sahibi: {self.sahip_adi} | "
              f"Bakiye: {self.bakiye:.2f} TL")

    def gecmisi_goster(self):
        print(f"\n--- {self.hesap_no} numaralı hesabın işlem geçmişi ---")
        if not self.gecmis:
            print("Bu hesapta henüz işlem yapılmamış.")
            return
        print(f"{'Tarih':<20} {'İşlem Türü':<28} {'Tutar':>12} {'Bakiye':>12}")
        for islem in self.gecmis:
            print(f"{islem['tarih']:<20} {islem['tur']:<28} "
                  f"{islem['tutar']:>9.2f} TL {islem['bakiye']:>9.2f} TL")

    # --- JSON'a kaydetmek için nesneyi sözlüğe, sözlüğü nesneye çevirme ---
    def sozluge_cevir(self):
        return {
            "sahip_adi": self.sahip_adi,
            "hesap_no": self.hesap_no,
            "bakiye": self.bakiye,
            "gecmis": self.gecmis,
        }

    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(veri["sahip_adi"], veri["hesap_no"], veri["bakiye"], veri["gecmis"])


class Banka:
    """Tüm hesapları bir sözlükte (hesap_no -> Hesap) tutar ve yönetir."""

    def __init__(self, kayit_dosyasi):
        self.kayit_dosyasi = kayit_dosyasi
        self.hesaplar = {}
        self.sonraki_hesap_no = ILK_HESAP_NUMARASI

    def hesap_ac(self, sahip_adi, ilk_bakiye=0.0):
        hesap_no = self.sonraki_hesap_no
        self.sonraki_hesap_no += 1
        yeni_hesap = Hesap(sahip_adi, hesap_no)
        if ilk_bakiye > 0:
            yeni_hesap.para_yatir(ilk_bakiye, "Hesap açılışı")
        self.hesaplar[hesap_no] = yeni_hesap
        return yeni_hesap

    def hesap_bul(self, hesap_no):
        hesap = self.hesaplar.get(hesap_no)  # Yoksa None döner, KeyError vermez
        if hesap is None:
            raise BankaHatasi(f"{hesap_no} numaralı bir hesap bulunamadı.")
        return hesap

    def transfer_yap(self, gonderen_no, alici_no, tutar):
        """Bonus: Bir hesaptan diğerine para gönderir."""
        if gonderen_no == alici_no:
            raise BankaHatasi("Bir hesaptan aynı hesaba transfer yapılamaz.")
        gonderen = self.hesap_bul(gonderen_no)
        alici = self.hesap_bul(alici_no)
        # Önce para çekiyoruz; yetersiz bakiye varsa hata burada oluşur ve
        # alıcının hesabına hiç para eklenmemiş olur.
        gonderen.para_cek(tutar, f"Transfer gönderildi -> {alici_no}")
        alici.para_yatir(tutar, f"Transfer alındı <- {gonderen_no}")

    def hesaplari_listele(self):
        if not self.hesaplar:
            print("Sistemde kayıtlı hesap yok.")
            return
        for hesap in self.hesaplar.values():
            hesap.bakiye_goruntule()

    # --- Bonus: JSON ile kaydetme / yükleme ---
    def kaydet(self):
        veri = {
            "sonraki_hesap_no": self.sonraki_hesap_no,
            "hesaplar": [h.sozluge_cevir() for h in self.hesaplar.values()],
        }
        with open(self.kayit_dosyasi, "w", encoding="utf-8") as dosya:
            json.dump(veri, dosya, ensure_ascii=False, indent=2)

    def yukle(self):
        """Kayıt dosyası varsa hesapları yükler. Yoksa boş başlar."""
        if not os.path.exists(self.kayit_dosyasi):
            return
        try:
            with open(self.kayit_dosyasi, "r", encoding="utf-8") as dosya:
                veri = json.load(dosya)
            for hesap_verisi in veri["hesaplar"]:
                hesap = Hesap.sozlukten_olustur(hesap_verisi)
                self.hesaplar[hesap.hesap_no] = hesap
            self.sonraki_hesap_no = veri["sonraki_hesap_no"]
            print(f"{len(self.hesaplar)} hesap kayıt dosyasından yüklendi.")
        except (json.JSONDecodeError, KeyError, TypeError):
            print("Uyarı: Kayıt dosyası bozuk, boş bir sistemle başlanıyor.")
            self.hesaplar = {}
            self.sonraki_hesap_no = ILK_HESAP_NUMARASI


# ---------- Kullanıcıdan girdi alma yardımcıları ----------

def tutar_al(mesaj):
    """Geçerli bir sayı girilene kadar sorar. Negatiflik kontrolü Hesap sınıfında."""
    while True:
        girdi = input(mesaj).strip().replace(",", ".")
        try:
            tutar = float(girdi)
        except ValueError:
            print("  Uyarı: Lütfen geçerli bir tutar giriniz (örn: 250 veya 99.90).")
            continue
        if tutar != tutar or tutar in (float("inf"), float("-inf")):  # nan / sonsuz
            print("  Uyarı: Lütfen geçerli bir tutar giriniz.")
            continue
        return round(tutar, 2)


def hesap_no_al(mesaj):
    while True:
        girdi = input(mesaj).strip()
        try:
            return int(girdi)
        except ValueError:
            print("  Uyarı: Hesap numarası sadece rakamlardan oluşmalıdır.")


# ---------- Menü işlemleri ----------

def menu_hesap_ac(banka):
    sahip_adi = input("Hesap sahibinin adı soyadı: ").strip()
    if not sahip_adi:
        raise BankaHatasi("Hesap sahibinin adı boş bırakılamaz.")
    ilk_bakiye = tutar_al("Açılış bakiyesi (yoksa 0): ")
    if ilk_bakiye < 0:
        raise BankaHatasi("Açılış bakiyesi negatif olamaz.")
    hesap = banka.hesap_ac(sahip_adi, ilk_bakiye)
    print(f"Hesap açıldı. Hesap numaranız: {hesap.hesap_no}")


def menu_para_yatir(banka):
    hesap = banka.hesap_bul(hesap_no_al("Hesap numarası: "))
    hesap.para_yatir(tutar_al("Yatırılacak tutar: "))
    print(f"İşlem başarılı. Yeni bakiye: {hesap.bakiye:.2f} TL")


def menu_para_cek(banka):
    hesap = banka.hesap_bul(hesap_no_al("Hesap numarası: "))
    hesap.para_cek(tutar_al("Çekilecek tutar: "))
    print(f"İşlem başarılı. Yeni bakiye: {hesap.bakiye:.2f} TL")


def menu_bakiye(banka):
    banka.hesap_bul(hesap_no_al("Hesap numarası: ")).bakiye_goruntule()


def menu_gecmis(banka):
    banka.hesap_bul(hesap_no_al("Hesap numarası: ")).gecmisi_goster()


def menu_transfer(banka):
    gonderen_no = hesap_no_al("Gönderen hesap numarası: ")
    alici_no = hesap_no_al("Alıcı hesap numarası   : ")
    tutar = tutar_al("Transfer tutarı: ")
    banka.transfer_yap(gonderen_no, alici_no, tutar)
    print("Transfer başarıyla tamamlandı.")


# Menü numarası -> (menüde görünen yazı, çağrılacak fonksiyon)
MENU = {
    "1": ("Hesap aç", menu_hesap_ac),
    "2": ("Para yatır", menu_para_yatir),
    "3": ("Para çek", menu_para_cek),
    "4": ("Bakiye görüntüle", menu_bakiye),
    "5": ("İşlem geçmişi", menu_gecmis),
    "6": ("Para transferi (bonus)", menu_transfer),
    "7": ("Tüm hesapları listele", lambda banka: banka.hesaplari_listele()),
}


def menuyu_goster():
    print("\n========= BANKA SİSTEMİ =========")
    for numara, (yazi, _) in MENU.items():
        print(f"{numara}. {yazi}")
    print("0. Çıkış")


def main():
    banka = Banka(KAYIT_DOSYASI)
    banka.yukle()

    try:
        while True:
            menuyu_goster()
            secim = input("Seçiminiz: ").strip()

            if secim == "0":
                break
            if secim not in MENU:
                print("  Uyarı: Geçersiz seçim.")
                continue

            _, islem_fonksiyonu = MENU[secim]
            try:
                islem_fonksiyonu(banka)
                banka.kaydet()  # Her başarılı işlemden sonra dosyaya kaydet
            except BankaHatasi as hata:
                # Negatif tutar, olmayan hesap, yetersiz bakiye vb. burada yakalanır.
                print(f"  Hata: {hata}")
            except OSError:
                print("  Uyarı: Veriler dosyaya kaydedilemedi.")
    except (KeyboardInterrupt, EOFError):
        print()

    print("Programdan çıkılıyor. Hesap bilgileriniz kaydedildi.")


if __name__ == "__main__":
    main()
