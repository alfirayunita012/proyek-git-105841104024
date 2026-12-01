# kalkulator.py - Kalkulator Interaktif

def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return a / b


def baca_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input tidak valid! Masukkan angka.")


if __name__ == "__main__":
    tampilkan_menu()
    print("\nContoh operasi:")
    print("5 + 3 =", tambah(5, 3))
    print("8 - 2 =", kurang(8, 2))
    print("4 x 3 =", kali(4, 3))
    print("10 : 2 =", bagi(10, 2))
    print("10 : 0 =", bagi(10, 0))

    print("\nUji validasi input:")
    angka = baca_angka("Masukkan angka: ")
    print("Angka yang dimasukkan:", angka)