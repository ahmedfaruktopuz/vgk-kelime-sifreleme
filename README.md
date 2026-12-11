# VGK – Kelime Şifreleme ve Çözme Aracı

Tkinter tabanlı, harf → alfabe sırası → kare dönüşümüne dayanan basit bir
kelime şifreleme/çözme masaüstü uygulaması.

> **Eğitim amaçlıdır.** Anahtarsız, tersinir bir kodlamadır; gerçek
> güvenlik veya gizlilik sağlamaz. Hassas veri için AES-GCM gibi standart
> algoritmalar kullanın.

## Özellikler
- Çok kelimeli metin girişi (boşlukla ayrılmış)
- Şifreleme ve çözme tek arayüzde
- Bağımlılıksız (yalnızca standart kütüphane: `tkinter`, `math`)
- Windows için tek dosyalık `.exe` (Releases)

## Algoritma

**Şifreleme:** `E(h) = sıra(h)²`

1. Girdi küçük harfe çevrilir ve boşluklara göre kelimelere ayrılır.
2. Her harf, 29 harflik tabloda (`a=1 … q=17, r=18 … z=26, ç=27, ğ=28, ı=29`)
   sırasına çevrilir.
3. Bu sayı karesiyle değiştirilir. Örnek: `ev` → `e=5, v=22` → `25, 484`

**Çözme:** `D(n) = tablo[⌊√n⌋]`

Karekök alınır, tamsayıya indirgenir, tablodan harfe geri çevrilir.

Karmaşıklık: O(n). Dönüşüm bire birdir, harf sıklığı bilgisi korunur
(monoalfabetik yerine koyma şifresi), bu yüzden kırılması önemsizdir.

## Kullanı

### Kaynaktan çalıştırma
```bash
python vgk.py        # Python 3.10+
```

### Exe derleme
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name VGK vgk.py
# çıktı: dist/VGK.exe
```

## Giriş/çıkış biçimi
| İşlem | Girdi | Çıktı |
|---|---|---|
| Şifrele | `ev kapı` | `25, 484; 121, 1, 256, 729, 841` |
| Çöz | `25, 484; 121, 1, 256, 729, 841` | `ev kapı` |

Kelimeler `;`, kelime içindeki sayılar `,` ile ayrılır.

## Bilinen sınırlamalar
- `ö`, `ş`, `ü` ve alfabe dışı karakterler (rakam, noktalama) sessizce atlanır.
- Python'un `str.lower()` işlemi `I` harfini `i` yapar (`ı` değil).
- Çözme sırasında tam kare olmayan sayılar aşağı yuvarlanır.


