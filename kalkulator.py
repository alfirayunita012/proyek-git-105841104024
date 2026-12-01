# kalkulator.py - Kalkulator Interaktif

riwayat = []


def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Lihat Riwayat")
    print("6. Keluar")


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


def simpan_riwayat(operasi, hasil):
    riwayat.append(f"{operasi} = {hasil}")


def tampilkan_riwayat():
    print("\n=== RIWAYAT PERHITUNGAN ===")
    if not riwayat:
        print("Belum ada riwayat perhitungan.")
    else:
        for nomor, data in enumerate(riwayat, start=1):
            print(f"{nomor}. {data}")


if __name__ == "__main__":
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ")

        if pilihan in ["1", "2", "3", "4"]:
            a = baca_angka("Masukkan angka pertama: ")
            b = baca_angka("Masukkan angka kedua: ")

            if pilihan == "1":
                hasil = tambah(a, b)
                operasi = f"{a} + {b}"
            elif pilihan == "2":
                hasil = kurang(a, b)
                operasi = f"{a} - {b}"
            elif pilihan == "3":
                hasil = kali(a, b)
                operasi = f"{a} x {b}"
            else:
                hasil = bagi(a, b)
                operasi = f"{a} : {b}"

            print("Hasil:", hasil)

            if not isinstance(hasil, str):
                simpan_riwayat(operasi, hasil)

        elif pilihan == "5":
            tampilkan_riwayat()

        elif pilihan == "6":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak valid! Silakan pilih 1-6.")