"""
Program Enkripsi
Mendukung 4 tipe enkripsi:
1. Kata ke Kata (Penggantian huruf A-Z dengan Hero Dota)
2. Kata ke Angka (Representasi ASCII desimal)
3. Kata ke Simbol (Pemetaan ke simbol khusus)
4. Kata ke Campuran dari ketiganya (Kombinasi Hero Dota, angka ASCII, dan simbol)
"""

import sys

# Peta Hero Dota untuk huruf A-Z
DOTA_HEROES = {
    'A': 'Axe',
    'B': 'Bane',
    'C': 'Chen',
    'D': 'Doom',
    'E': 'Enigma',
    'F': 'FacelessVoid',
    'G': 'Grimstroke',
    'H': 'Huskar',
    'I': 'Invoker',
    'J': 'Juggernaut',
    'K': 'Kunkka',
    'L': 'Lina',
    'M': 'Mirana',
    'N': 'Necrophos',
    'O': 'Oracle',
    'P': 'Pudge',
    'Q': 'QueenOfPain',
    'R': 'Riki',
    'S': 'Sniper',
    'T': 'Tiny',
    'U': 'Ursa',
    'V': 'Viper',
    'W': 'Weaver',
    'X': 'Xin',
    'Y': 'Yurnero',
    'Z': 'Zeus',
}

# Peta simbol unik untuk 26 huruf alfabet
SYMBOL_MAP = {
    'a': '@', 'b': '#', 'c': '$', 'd': '%', 'e': '&',
    'f': '*', 'g': '(', 'h': ')', 'i': '!', 'j': '~',
    'k': '+', 'l': '=', 'm': '-', 'n': '_', 'o': '<',
    'p': '>', 'q': '/', 'r': ',', 's': ';', 't': ':',
    'u': '{', 'v': '}', 'w': '[', 'x': ']', 'y': '|',
    'z': '?'
}


def enkripsi_kata_ke_kata(teks: str) -> str:
    """
    Enkripsi teks dengan mengganti huruf A-Z dengan nama hero Dota.
    - Huruf besar -> Nama hero Titlecase (misal: 'H' -> 'Huskar')
    - Huruf kecil -> Nama hero lowercase (misal: 'h' -> 'huskar')
    - Huruf berurutan dipisahkan tanda hubung '-'
    - Spasi dan karakter non-alfabet lainnya dipertahankan.
    """
    hasil = []
    i = 0
    n = len(teks)
    while i < n:
        char = teks[i]
        if char.upper() in DOTA_HEROES:
            hero = DOTA_HEROES[char.upper()]
            hasil.append(hero if char.isupper() else hero.lower())
            if i + 1 < n and teks[i + 1].upper() in DOTA_HEROES:
                hasil.append("-")
        else:
            hasil.append(char)
        i += 1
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
    - Angka dan karakter non-alfabet lainnya -> diawali tanda '\\' untuk mencegah tabrakan
    """
    hasil = []
    for char in teks:
        if char.lower() in SYMBOL_MAP and char.isalpha():
            if char.isupper():
                hasil.append('^' + SYMBOL_MAP[char.lower()])
            else:
                hasil.append(SYMBOL_MAP[char])
        elif char == ' ':
            hasil.append('.')
        else:
            hasil.append('\\' + char)
    return "".join(hasil)


def enkripsi_kata_ke_campuran(teks: str) -> str:
    """
    Enkripsi teks ke campuran nama hero Dota, angka, dan simbol.
    Setiap karakter dienkripsi menjadi 1 token: [HeroDota][3-digit Angka ASCII][Simbol]
    """
    tokens = []
    for char in teks:
        # Komponen hero Dota / kata
        if char.upper() in DOTA_HEROES:
            hero = DOTA_HEROES[char.upper()]
            komponen_kata = hero if char.isupper() else hero.lower()
        elif char == ' ':
            komponen_kata = 'Space'
        else:
            komponen_kata = 'Other'
        
        # Komponen angka (ASCII 3 digit)
        angka = f"{ord(char):03d}"
        
        # Komponen simbol
        simbol = SYMBOL_MAP.get(char.lower(), '.' if char == ' ' else '#')
        
        tokens.append(f"{komponen_kata}{angka}{simbol}")
    
    return " ".join(tokens)


def normalisasi_tipe(pilihan: str) -> str:
    pilihan = pilihan.strip().lower()
    if pilihan in ['1', 'kata ke kata', 'kata-ke-kata', 'kata', 'hero', 'dota']:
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
        print("  1. Kata ke kata (Hero Dota)")
        print("  2. Kata ke angka")
        print("  3. Kata ke simbol")
        print("  4. Kata ke campuran dari ketiganya")
        tipe_input = input("Masukkan pilihan (1-4 / nama tipe): ")

    teks = teks.lstrip('\ufeff\xef\xbb\xbfï»¿')

    tipe = normalisasi_tipe(tipe_input)
    while not tipe:
        print("[Error] Tipe enkripsi tidak valid!")
        tipe_input = input("Silakan pilih kembali (1: kata/dota, 2: angka, 3: simbol, 4: campuran): ")
        tipe = normalisasi_tipe(tipe_input)

    if tipe == 'kata':
        label = "Kata ke Kata (Hero Dota)"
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
