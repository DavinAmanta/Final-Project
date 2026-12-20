from manajemen_data import tambah_data, hapus_data, edit_data
from pencarian_data import cari_mahasiswa, tampil_semua_data
from donor_darah import menu_donor_darah
from info_ultah import ulang_tahun_mendatang

data_mahasiswa = [
    {
        "nim": "M001",
        "nama": "Andi",
        "alamat": "Solo",
        "tanggal_lahir": "20-12-2006",
        "gender": "L",
        "no_hp": "081234560001",
        "golongan_darah": "A",
        "tinggi_badan": 170,
        "berat_badan": 63
    },
    {
        "nim": "M002",
        "nama": "Budi",
        "alamat": "Yogyakarta",
        "tanggal_lahir": "02-01-2005",
        "gender": "L",
        "no_hp": "081234560001",
        "golongan_darah": "A",
        "tinggi_badan": 170,
        "berat_badan": 63
    },
    {
        "nim": "M003",
        "nama": "Cindy",
        "alamat": "Bandung",
        "tanggal_lahir": "10-10-2004",
        "gender": "P",
        "no_hp": "081234560001",
        "golongan_darah": "A",
        "tinggi_badan": 160,
        "berat_badan": 43
    },
]

def menu_manajemen_data():
    while True:
        print("\n========================================")
        print("         MANAJEMEN DATA MAHASISWA")
        print("========================================")
        print("1. Tambah Data")
        print("2. Hapus Data")
        print("3. Edit Data")
        print("4. Kembali ke Menu Utama")
        print("========================================")

        pilihan = input("Pilihan menu: ")

        if pilihan == "1":
            tambah_data(data_mahasiswa)

        elif pilihan == "2":
            hapus_data(data_mahasiswa)

        elif pilihan == "3":
            edit_data(data_mahasiswa)

        elif pilihan == "4":
            break

        else:
            print("\nPilihan tidak valid! Silakan coba lagi.")
    
def kembali_ke_menu():
    input("\nTekan ENTER untuk kembali ke Menu Utama...")

def menu_utama():
    while True:
        print("\n========================================")
        print("   APLIKASI MANAJEMEN DATA MAHASISWA")
        print("========================================")
        print("1. Manajemen Data")
        print("2. Cari Data")
        print("3. Tampil Semua Data")
        print("4. Rekomendasi Donor Darah")
        print("5. Siapa Akan Ulang Tahun?")
        print("6. Exit")
        print("========================================")

        pilihan = input("Pilihan menu: ")

        if pilihan == "1":
            menu_manajemen_data()

        elif pilihan == "2":
            cari_mahasiswa(
                nim=input("Masukkan NIM mahasiswa yang ingin dicari: "),
                data_mahasiswa=data_mahasiswa
            )
            kembali_ke_menu()

        elif pilihan == "3":
            tampil_semua_data(data_mahasiswa)
            kembali_ke_menu()

        elif pilihan == "4":
            menu_donor_darah(data_mahasiswa)
            kembali_ke_menu()

        elif pilihan == "5":
            ulang_tahun_mendatang(data_mahasiswa)
            kembali_ke_menu()

        elif pilihan == "6":
            print("\nTerima kasih telah menggunakan aplikasi")
            print("manajemen data mahasiswa.")
            print("\nProgram selesai.")
            break

        else:
            print("\nPilihan tidak valid! Silakan pilih kembali.")


if __name__ == "__main__":
    menu_utama()