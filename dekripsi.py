"""
Program Dekripsi
Mendukung 4 tipe dekripsi:
1. Kata ke Kata (Pembalikan Caesar Shift -5)
2. Kata ke Angka (Pembalikan dari representasi ASCII)
3. Kata ke Simbol (Pembalikan dari pemetaan simbol)
4. Kata ke Campuran dari ketiganya (Pembalikan dari token campuran huruf, angka, simbol)
"""

import sys
import re

# Peta simbol untuk pembalikannya
SYMBOL_MAP = {
    'a': '@', 'b': '#', 'c': '$', 'd': '%', 'e': '&',
    'f': '*', 'g': '(', 'h': ')', 'i': '!', 'j': '~',
    'k': '+', 'l': '=', 'm': '-', 'n': '_', 'o': '<',
    'p': '>', 'q': '/', 'r': ',', 's': ';', 't': ':',
    'u': '{', 'v': '}', 'w': '[', 'x': ']', 'y': '|',
    'z': '?'
}
REVERSE_SYMBOL_MAP = {v: k for k, v in SYMBOL_MAP.items()}


def dekripsi_kata_ke_kata(terenkripsi: str, shift: int = 5) -> str:
    """Dekripsi teks dari pergeseran Caesar cipher dengan membalikkan nilai shift."""
    hasil = []
    for char in terenkripsi:
        if 'a' <= char <= 'z':
            hasil.append(chr((ord(char) - ord('a') - shift) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            hasil.append(chr((ord(char) - ord('A') - shift) % 26 + ord('A')))
        else:
            hasil.append(char)
    return "".join(hasil)


def dekripsi_kata_ke_angka(terenkripsi: str) -> str:
    """Dekripsi representasi angka (dipisahkan tanda hubung, spasi, atau koma) kembali ke teks."""
    bagian = re.split(r'[\s\-,]+', terenkripsi.strip())
    hasil = []
    for item in bagian:
        if item:
            try:
                hasil.append(chr(int(item)))
            except ValueError:
                hasil.append(item)
    return "".join(hasil)


def dekripsi_kata_ke_simbol(terenkripsi: str) -> str:
    """
    Dekripsi simbol khusus kembali ke teks asli:
    - '^' + simbol -> huruf besar
    - simbol -> huruf kecil
    - '.' atau spasi -> spasi
    - '\\' + angka -> angka
    """
    hasil = []
    i = 0
    n = len(terenkripsi)
    while i < n:
        if terenkripsi[i] == '^' and i + 1 < n and terenkripsi[i + 1] in REVERSE_SYMBOL_MAP:
            hasil.append(REVERSE_SYMBOL_MAP[terenkripsi[i + 1]].upper())
            i += 2
        elif terenkripsi[i] == '\\' and i + 1 < n and terenkripsi[i + 1].isdigit():
            hasil.append(terenkripsi[i + 1])
            i += 2
        elif terenkripsi[i] in REVERSE_SYMBOL_MAP:
            hasil.append(REVERSE_SYMBOL_MAP[terenkripsi[i]])
            i += 1
        elif terenkripsi[i] == '.':
            hasil.append(' ')
            i += 1
        elif terenkripsi[i] == ' ':
            hasil.append(' ')
            i += 1
        else:
            hasil.append(terenkripsi[i])
            i += 1
    return "".join(hasil)


def dekripsi_kata_ke_campuran(terenkripsi: str) -> str:
    """
    Dekripsi token campuran huruf, angka, dan simbol.
    Mengekstrak nilai ASCII (3 digit angka) dari setiap token untuk mengembalikan karakter asli.
    """
    # Mencocokkan nilai kode angka ASCII pada setiap token
    pola_angka = re.findall(r'(\d{1,4})', terenkripsi)
    hasil = []
    for kode in pola_angka:
        try:
            hasil.append(chr(int(kode)))
        except ValueError:
            pass
    return "".join(hasil)


def normalisasi_tipe(pilihan: str) -> str:
    pilihan = pilihan.strip().lower()
    if pilihan in ['1', 'kata ke kata', 'kata-ke-kata', 'kata']:
        return 'kata'
    elif pilihan in ['2', 'kata ke angka', 'kata-ke-angka', 'angka']:
        return 'angka'
    elif pilihan in ['3', 'kata ke simbol', 'kata-ke-simbol', 'simbol']:
        return 'simbol'
    elif pilihan in ['4', 'kata ke campuran', 'kata ke campuran dari ketiganya', 'campuran']:
        return 'campuran'
    return None


def main():
    print("=" * 50)
    print("                PROGRAM DEKRIPSI")
    print("=" * 50)

    # Cek apakah ada argumen dari command line
    if len(sys.argv) >= 3:
        data_terenkripsi = sys.argv[1]
        tipe_input = sys.argv[2]
    else:
        data_terenkripsi = input("Masukkan data terenkripsi: ")
        print("\nPilih Tipe Dekripsi yang Sesuai:")
        print("  1. Kata ke kata")
        print("  2. Kata ke angka")
        print("  3. Kata ke simbol")
        print("  4. Kata ke campuran dari ketiganya")
        tipe_input = input("Masukkan pilihan (1-4 / nama tipe): ")

    data_terenkripsi = data_terenkripsi.lstrip('\ufeff\xef\xbb\xbfï»¿')

    tipe = normalisasi_tipe(tipe_input)
    while not tipe:
        print("[Error] Tipe enkripsi tidak valid!")
        tipe_input = input("Silakan pilih kembali (1: kata, 2: angka, 3: simbol, 4: campuran): ")
        tipe = normalisasi_tipe(tipe_input)

    if tipe == 'kata':
        label = "Kata ke Kata"
        hasil = dekripsi_kata_ke_kata(data_terenkripsi)
    elif tipe == 'angka':
        label = "Kata ke Angka"
        hasil = dekripsi_kata_ke_angka(data_terenkripsi)
    elif tipe == 'simbol':
        label = "Kata ke Simbol"
        hasil = dekripsi_kata_ke_simbol(data_terenkripsi)
    elif tipe == 'campuran':
        label = "Kata ke Campuran dari Ketiganya"
        hasil = dekripsi_kata_ke_campuran(data_terenkripsi)

    print("\n" + "-" * 50)
    print(f"Tipe Dekripsi   : {label}")
    print(f"Data Terenkripsi: {data_terenkripsi}")
    print(f"Hasil Dekripsi  : {hasil}")
    print("-" * 50)


if __name__ == "__main__":
    main()
