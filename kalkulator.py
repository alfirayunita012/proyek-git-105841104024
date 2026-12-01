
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


if __name__ == "__main__":
    tampilkan_menu()
    print("\nContoh operasi:")
    print("5 + 3 =", tambah(5, 3))
    print("8 - 2 =", kurang(8, 2))
