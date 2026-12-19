from datetime import datetime

def validasi_data(data, data_mahasiswa):
    kolom_wajib = [
        "nim",
        "nama",
        "alamat",
        "tanggal_lahir",
        "gender",
        "no_hp",
        "golongan_darah",
        "tinggi_badan",
        "berat_badan"
    ]

    # Memeriksa kelengkapan data
    for kolom in kolom_wajib:
        if kolom not in data or str(data[kolom]).strip() == "":
            return False, f"{kolom} belum diisi."

    # Memeriksa NIM duplikat
    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"] == data["nim"]:
            return False, "NIM sudah terdaftar."

    # Memeriksa format tanggal lahir
    try:
        datetime.strptime(data["tanggal_lahir"], "%d-%m-%Y")
    except ValueError:
        return False, "Format tanggal lahir harus DD-MM-YYYY."

    # Memeriksa gender
    if data["gender"].upper() not in ["L", "P"]:
        return False, "Gender harus L atau P."

    # Memeriksa golongan darah
    if data["golongan_darah"].upper() not in ["A", "B", "AB", "O"]:
        return False, "Golongan darah tidak valid."

    # Memeriksa tinggi dan berat badan
    try:
        tinggi = int(data["tinggi_badan"])
        berat = int(data["berat_badan"])

        if tinggi <= 0 or berat <= 0:
            return False, "Tinggi dan berat badan harus lebih dari 0."

    except ValueError:
        return False, "Tinggi dan berat badan harus berupa angka."

    return True, "Data valid."




def tambah_data(data_mahasiswa):
    while True:
        print("\n=== MENU 1: TAMBAH DATA ===")

        data_baru = {
            "nim": input("Masukkan NIM: ").strip(),
            "nama": input("Masukkan Nama: ").strip(),
            "alamat": input("Masukkan Alamat: ").strip(),
            "tanggal_lahir": input("Masukkan Tanggal Lahir: ").strip(),
            "gender": input("Masukkan Gender (L/P): ").strip().upper(),
            "no_hp": input("Masukkan Nomor HP: ").strip(),
            "golongan_darah": input("Masukkan Golongan Darah: ").strip().upper(),
            "tinggi_badan": input("Masukkan Tinggi Badan: ").strip(),
            "berat_badan": input("Masukkan Berat Badan: ").strip()
        }
        valid, pesan = validasi_data(data_baru, data_mahasiswa)

        if valid:
            data_baru["tinggi_badan"] = int(data_baru["tinggi_badan"])
            data_baru["berat_badan"] = int(data_baru["berat_badan"])

            data_mahasiswa.append(data_baru)
            print("Data mahasiswa berhasil ditambahkan!")
            break
        else:
            print("Gagal menambahkan data:", pesan)




def hapus_data(data_mahasiswa):
    print("\n=== MENU 2: HAPUS DATA ===")

    nim_dicari = input("Masukkan NIM mahasiswa yang ingin dihapus: ").strip()

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"] == nim_dicari:
            print("\nData mahasiswa ditemukan!")
            print("NIM  :", mahasiswa["nim"])
            print("Nama :", mahasiswa["nama"])

            konfirmasi = input(
                "Apakah Anda yakin ingin menghapus data ini? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                data_mahasiswa.remove(mahasiswa)
                print("Data mahasiswa berhasil dihapus!")
            elif konfirmasi == "n":
                print("Penghapusan data dibatalkan.")
            else:
                print("Pilihan tidak valid. Penghapusan dibatalkan.")

            return

    print("Data mahasiswa dengan NIM tersebut tidak ditemukan.")




def edit_data(data_mahasiswa):
    print("\n=== MENU 3: EDIT DATA ===")

    nim_dicari = input("Masukkan NIM mahasiswa yang ingin diedit: ").strip()

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"] == nim_dicari:
            print("\nData mahasiswa ditemukan!")
            print("\n=== DATA LAMA ===")

            for kolom, nilai in mahasiswa.items():
                print(f"{kolom}: {nilai}")

            print("\nKosongkan input jika tidak ingin mengubah data.")

            nama = input("Nama baru: ").strip()
            alamat = input("Alamat baru: ").strip()
            tanggal_lahir = input("Tanggal lahir baru: ").strip()
            gender = input("Gender baru (L/P): ").strip().upper()
            no_hp = input("Nomor HP baru: ").strip()
            golongan_darah = input("Golongan darah baru: ").strip().upper()
            tinggi = input("Tinggi badan baru: ").strip()
            berat = input("Berat badan baru: ").strip()

            if tanggal_lahir:
                try:
                    datetime.strptime(tanggal_lahir, "%d-%m-%Y")
                except ValueError:
                    print("Format tanggal lahir harus DD-MM-YYYY.")
                    return

            if gender and gender not in ["L", "P"]:
                print("Gender tidak valid. Gunakan L atau P.")
                return

            if golongan_darah and golongan_darah not in ["A", "B", "AB", "O"]:
                print("Golongan darah tidak valid.")
                return

            try:
                if tinggi and int(tinggi) <= 0:
                    print("Tinggi badan harus lebih dari 0.")
                    return

                if berat and int(berat) <= 0:
                    print("Berat badan harus lebih dari 0.")
                    return

            except ValueError:
                print("Tinggi dan berat badan harus berupa angka.")
                return

            if nama:
                mahasiswa["nama"] = nama
            if alamat:
                mahasiswa["alamat"] = alamat
            if tanggal_lahir:
                mahasiswa["tanggal_lahir"] = tanggal_lahir
            if gender:
                mahasiswa["gender"] = gender
            if no_hp:
                mahasiswa["no_hp"] = no_hp
            if golongan_darah:
                mahasiswa["golongan_darah"] = golongan_darah
            if tinggi:
                mahasiswa["tinggi_badan"] = int(tinggi)
            if berat:
                mahasiswa["berat_badan"] = int(berat)

            print("Data mahasiswa berhasil diperbarui!")
            return

    print("Data mahasiswa tidak ditemukan.")
