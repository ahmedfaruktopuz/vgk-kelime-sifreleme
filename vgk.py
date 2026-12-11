import tkinter as tk
import math

# Türkçe alfabe tablosu (orijinal uygulamada ö, ş, ü yok)
harf_sayilari = {
    'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8,
    'i': 9, 'j': 10, 'k': 11, 'l': 12, 'm': 13, 'n': 14, 'o': 15,
    'p': 16, 'q': 17, 'r': 18, 's': 19, 't': 20, 'u': 21, 'v': 22,
    'w': 23, 'x': 24, 'y': 25, 'z': 26, 'ç': 27, 'ğ': 28, 'ı': 29,
}
sayi_harfleri = {v: k for k, v in harf_sayilari.items()}


def kelime_sifrele(kelimeler):
    """Her harfi alfabedeki sırasının karesine çevirir."""
    sifreli_kelimeler = []
    for kelime in kelimeler:
        kelime = kelime.lower()
        sifre = []
        for harf in kelime:
            if harf not in harf_sayilari:
                continue
            sayi = harf_sayilari[harf]
            sifre.append(sayi ** 2)
        sifreli_kelimeler.append(sifre)
    return sifreli_kelimeler


def kelime_cozme(sifreli_kelimeler):
    """Sayıların karekökünü alıp harfe geri çevirir."""
    orijinal_kelimeler = []
    for sifreli_kelime in sifreli_kelimeler:
        kelime = ""
        for sayi in sifreli_kelime:
            karekok = int(math.sqrt(sayi))
            if karekok not in sayi_harfleri:
                continue
            kelime += sayi_harfleri[karekok]
        orijinal_kelimeler.append(kelime)
    return orijinal_kelimeler


def sifreleme_ve_cozme_gui():
    root = tk.Tk()
    root.title("Şifreleme ve Çözme")
    root.geometry("800x600")
    root.config(bg="#f0f0f0")

    header_label = tk.Label(root, text="Şifreleme ve Çözme Uygulaması",
                            font=("Helvetica", 18, "bold"), bg="#f0f0f0", fg="#333")
    header_label.pack(pady=20)

    kelime_label = tk.Label(root, text="Şifrelemek için kelime giriniz:",
                            font=("Helvetica", 14), bg="#f0f0f0", fg="#333")
    kelime_label.pack(pady=10)

    kelime_entry = tk.Entry(root, font=("Helvetica", 14), width=30)
    kelime_entry.pack(pady=10)

    sifre_label = tk.Label(root, text="Şifreli Sonuç:",
                           font=("Helvetica", 14), bg="#f0f0f0", fg="#333")
    sifre_label.pack(pady=10)

    sifre_result_label = tk.Label(root, text="", font=("Helvetica", 14),
                                  bg="lightgray", width=40, height=5)
    sifre_result_label.pack(pady=10)

    sifre_gir_label = tk.Label(root, text="Şifreli sayıları giriniz (virgül ile ayırın):",
                               font=("Helvetica", 14), bg="#f0f0f0", fg="#333")
    sifre_gir_label.pack(pady=10)

    sifre_gir_entry = tk.Entry(root, font=("Helvetica", 14), width=30)
    sifre_gir_entry.pack(pady=10)

    orijinal_label = tk.Label(root, text="Çözülmüş Sonuç:",
                              font=("Helvetica", 14), bg="#f0f0f0", fg="#333")
    orijinal_label.pack(pady=10)

    orijinal_result_label = tk.Label(root, text="", font=("Helvetica", 14),
                                     bg="lightgray", width=40, height=5)
    orijinal_result_label.pack(pady=10)

    def sifrele():
        kelimeler = kelime_entry.get().split()
        sifreli_kelimeler = kelime_sifrele(kelimeler)
        # Çıktı biçimi çözme girişiyle aynı: "25, 484; 121, 1, 256, 841"
        sifreli_str = "; ".join(", ".join(map(str, s)) for s in sifreli_kelimeler)
        sifre_result_label.config(text=sifreli_str)

    def coz():
        try:
            sifreli_input = sifre_gir_entry.get()
            sifreli_list = [list(map(int, item.split(",")))
                            for item in sifreli_input.split(";")]
            orijinal_str = " ".join(kelime_cozme(sifreli_list))
        except ValueError:
            orijinal_str = "Hatalı giriş! Örnek: 25, 484; 121, 1, 256, 841"
        orijinal_result_label.config(text=orijinal_str)

    sifrele_button = tk.Button(root, text="Şifrele", font=("Helvetica", 14),
                               width=15, height=2, bg="#4CAF50", fg="white",
                               relief="raised", command=sifrele)
    sifrele_button.pack(pady=10)

    coz_button = tk.Button(root, text="Çöz", font=("Helvetica", 14),
                           width=15, height=2, bg="#FF5722", fg="white",
                           relief="raised", command=coz)
    coz_button.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    sifreleme_ve_cozme_gui()
