
def tambah_data():
    print("\n=== TAMBAH DATA MAHASISWA ===")

    nim = input("Masukkan NIM  : ")
    nama = input("Masukkan Nama : ")

    while True:
        try:
            nilai = float(input("Masukkan Nilai: "))
            break
        except ValueError:
            print("Error! Nilai harus berupa angka. Silakan coba lagi.")

    with open("data_nilai.txt", "a", encoding="utf-8") as file:
        file.write(f"{nim},{nama},{nilai}\n")

    print("Data mahasiswa berhasil disimpan!")


def lihat_data():
    print("\n=== DATA NILAI MAHASISWA ===")

    try:
        with open("data_nilai.txt", "r", encoding="utf-8") as file:
            data = []
            total_nilai = 0
            jumlah = 0

            for baris in file:
                baris = baris.strip()

                if not baris:
                    continue

                bagian = baris.split(",")

                if len(bagian) != 3:
                    continue

                nim, nama, nilai = bagian

                try:
                    nilai = float(nilai)
                except ValueError:
                    continue

                data.append((nim, nama, nilai))
                total_nilai += nilai
                jumlah += 1

            if jumlah == 0:
                print("Belum ada data mahasiswa.")
                return

            print("-" * 55)
            print(f"{'NIM':<15} {'NAMA':<25} {'NILAI':>10}")
            print("-" * 55)

            for nim, nama, nilai in data:
                print(f"{nim:<15} {nama:<25} {nilai:>10.2f}")

            print("-" * 55)

            rata_rata = total_nilai / jumlah
            print(f"Jumlah Mahasiswa : {jumlah}")
            print(f"Rata-rata Nilai  : {rata_rata:.2f}")

    except FileNotFoundError:
        print("File data_nilai.txt belum tersedia.")


def main():
    while True:
        print("\n===== MENU UTAMA =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            tambah_data()

        elif pilihan == "2":
            lihat_data()

        elif pilihan == "3":
            print("Program selesai. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid! Silakan pilih 1-3.")


main()
