"""
Program Enkripsi
Mendukung 4 tipe enkripsi:
1. Kata ke Kata (Caesar Shift +5)
2. Kata ke Angka (Representasi ASCII desimal)
3. Kata ke Simbol (Pemetaan ke simbol khusus)
4. Kata ke Campuran dari ketiganya (Kombinasi huruf, angka ASCII, dan simbol)
"""

import sys

# Peta simbol unik untuk 26 huruf alfabet
SYMBOL_MAP = {
    'a': '@', 'b': '#', 'c': '$', 'd': '%', 'e': '&',
    'f': '*', 'g': '(', 'h': ')', 'i': '!', 'j': '~',
    'k': '+', 'l': '=', 'm': '-', 'n': '_', 'o': '<',
    'p': '>', 'q': '/', 'r': ',', 's': ';', 't': ':',
    'u': '{', 'v': '}', 'w': '[', 'x': ']', 'y': '|',
    'z': '?'
}


def enkripsi_kata_ke_kata(teks: str, shift: int = 5) -> str:
    """Enkripsi teks ke teks lain menggunakan pergeseran huruf (Caesar Cipher)."""
    hasil = []
    for char in teks:
        if 'a' <= char <= 'z':
            hasil.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            hasil.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
        else:
            hasil.append(char)
    return "".join(hasil)


def enkripsi_kata_ke_angka(teks: str) -> str:
    """Enkripsi teks ke representasi angka (kode ASCII dipisahkan tanda hubung)."""
    return "-".join(str(ord(char)) for char in teks)


def enkripsi_kata_ke_simbol(teks: str) -> str:
    """
    Enkripsi teks ke simbol khusus:
    - Huruf kecil -> simbol langsung
    - Huruf besar -> diawali tanda '^' + simbol
    - Spasi -> tanda titik '.'
    - Angka -> diawali tanda '\\' + angka
    - Karakter lain -> dipertahankan
    """
    hasil = []
    for char in teks:
        if char in SYMBOL_MAP:
            hasil.append(SYMBOL_MAP[char])
        elif char.lower() in SYMBOL_MAP and char.isupper():
            hasil.append('^' + SYMBOL_MAP[char.lower()])
        elif char == ' ':
            hasil.append('.')
        elif char.isdigit():
            hasil.append('\\' + char)
        else:
            hasil.append(char)
    return "".join(hasil)


def enkripsi_kata_ke_campuran(teks: str) -> str:
    """
    Enkripsi teks ke campuran huruf, angka, dan simbol.
    Setiap karakter dienkripsi menjadi 1 token: [Huruf][3-digit Angka ASCII][Simbol]
    """
    tokens = []
    for char in teks:
        # Komponen huruf
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            huruf = chr((ord(char) - base + 5) % 26 + base)
        elif char == ' ':
            huruf = 'X'
        else:
            huruf = 'Z'
        
        # Komponen angka (ASCII 3 digit)
        angka = f"{ord(char):03d}"
        
        # Komponen simbol
        simbol = SYMBOL_MAP.get(char.lower(), '.' if char == ' ' else '#')
        
        tokens.append(f"{huruf}{angka}{simbol}")
    
    return " ".join(tokens)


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
    print("                PROGRAM ENKRIPSI")
    print("=" * 50)

    # Cek apakah ada argumen dari command line
    if len(sys.argv) >= 3:
        teks = sys.argv[1]
        tipe_input = sys.argv[2]
    else:
        teks = input("Masukkan kata / teks yang ingin dienkripsi: ")
        print("\nPilih Tipe Enkripsi:")
        print("  1. Kata ke kata")
        print("  2. Kata ke angka")
        print("  3. Kata ke simbol")
        print("  4. Kata ke campuran dari ketiganya")
        tipe_input = input("Masukkan pilihan (1-4 / nama tipe): ")

    teks = teks.lstrip('\ufeff\xef\xbb\xbfï»¿')

    tipe = normalisasi_tipe(tipe_input)
    while not tipe:
        print("[Error] Tipe enkripsi tidak valid!")
        tipe_input = input("Silakan pilih kembali (1: kata, 2: angka, 3: simbol, 4: campuran): ")
        tipe = normalisasi_tipe(tipe_input)

    if tipe == 'kata':
        label = "Kata ke Kata"
        hasil = enkripsi_kata_ke_kata(teks)
    elif tipe == 'angka':
        label = "Kata ke Angka"
        hasil = enkripsi_kata_ke_angka(teks)
    elif tipe == 'simbol':
        label = "Kata ke Simbol"
        hasil = enkripsi_kata_ke_simbol(teks)
    elif tipe == 'campuran':
        label = "Kata ke Campuran dari Ketiganya"
        hasil = enkripsi_kata_ke_campuran(teks)

    print("\n" + "-" * 50)
    print(f"Tipe Enkripsi   : {label}")
    print(f"Teks Asli       : {teks}")
    print(f"Hasil Enkripsi  : {hasil}")
    print("-" * 50)


if __name__ == "__main__":
    main()
