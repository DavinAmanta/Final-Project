def cari_mahasiswa(data_mahasiswa, nim):
	# Melakukan pencarian berdasarkan NIM
	for mahasiswa in data_mahasiswa:
		if mahasiswa["nim"] == nim:
			print("\n=== DATA MAHASISWA DITEMUKAN ===")
			print("NIM             :", mahasiswa["nim"])
			print("Nama            :", mahasiswa["nama"])
			print("Alamat          :", mahasiswa["alamat"])
			print("Tanggal lahir   :", mahasiswa["tanggal_lahir"])
			print("Gender          :", mahasiswa["gender"])
			print("Nomor HP        :", mahasiswa["no_hp"])
			print("Golongan darah  :", mahasiswa["golongan_darah"])
			print("Tinggi badan    :", mahasiswa["tinggi_badan"], "cm")
			print("Berat badan     :", mahasiswa["berat_badan"], "kg")
			return mahasiswa

	# Jika NIM tidak ditemukan
	print("\nData mahasiswa tidak ditemukan.")
	return None

def tampil_semua_data(data_mahasiswa):
    print("\n=== DAFTAR MAHASISWA ===")

    if len(data_mahasiswa) == 0:
        print("\nData mahasiswa masih kosong.")
        return

    for i, mahasiswa in enumerate(data_mahasiswa, start=1):
        print(f"\nData Mahasiswa ke-{i}")
        print("-" * 40)
        print("NIM             :", mahasiswa["nim"])
        print("Nama            :", mahasiswa["nama"])
        print("Alamat          :", mahasiswa["alamat"])
        print("Tanggal lahir   :", mahasiswa["tanggal_lahir"])
        print("Gender          :", "Laki-laki" if mahasiswa["gender"] == "L" else "Perempuan")
        print("Nomor HP        :", mahasiswa["no_hp"])
        print("Golongan darah  :", mahasiswa["golongan_darah"])
        print("Tinggi badan    :", mahasiswa["tinggi_badan"], "cm")
        print("Berat badan     :", mahasiswa["berat_badan"], "kg")

    print("\n" + "-" * 40)
    print("Jumlah mahasiswa:", len(data_mahasiswa))