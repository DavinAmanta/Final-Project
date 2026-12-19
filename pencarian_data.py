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
