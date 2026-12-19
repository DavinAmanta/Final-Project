
def hitung_bmi(berat, tinggi):
    tinggi_meter = tinggi / 100
    bmi = berat / (tinggi_meter ** 2)

    return bmi


def cek_status_bb(bmi):

    if bmi < 18.5:
        return "Berat Badan Kurang"

    elif 18.5 <= bmi < 23:
        return "Ideal"

    elif 23 <= bmi < 25:
        return "Kelebihan Berat Badan"

    elif 25 <= bmi < 30:
        return "Obesitas 1"

    else:
        return "Obesitas 2"



def rekomendasi_donor(data_mahasiswa):

    golongan_dicari = input(
        "Golongan darah yang dibutuhkan (A/B/AB/O): "
    ).strip().upper()

    if golongan_dicari not in ["A", "B", "AB", "O"]:
        print("Golongan darah tidak valid!")
        return None

    hasil = []

    for mahasiswa in data_mahasiswa:

        if mahasiswa["golongan_darah"].upper() == golongan_dicari:

            bmi = hitung_bmi(
                mahasiswa["berat_badan"],
                mahasiswa["tinggi_badan"]
            )

            status = cek_status_bb(bmi)

            if status == "Ideal":
                hasil.append(mahasiswa)

    return hasil


def tampilkan_rekomendasi(hasil):

    print("\n=== REKOMENDASI DONOR DARAH ===")

    if len(hasil) == 0:
        print("Tidak ditemukan mahasiswa yang memenuhi kriteria.")
        return

    for nomor, mahasiswa in enumerate(hasil, start=1):

        bmi = hitung_bmi(
            mahasiswa["berat_badan"],
            mahasiswa["tinggi_badan"]
        )

        status = cek_status_bb(bmi)

        gender = "Laki-laki" if mahasiswa["gender"] == "L" else "Perempuan"

        print(f"\n{nomor}. {mahasiswa['nama']}")
        print(f"   NIM             : {mahasiswa['nim']}")
        print(f"   Gender          : {gender}")
        print(f"   Golongan darah  : {mahasiswa['golongan_darah']}")
        print(f"   Tinggi badan    : {mahasiswa['tinggi_badan']} cm")
        print(f"   Berat badan     : {mahasiswa['berat_badan']} kg")
        print(f"   Status BB       : {status}")
        print(f"   Nomor HP        : {mahasiswa['no_hp']}")

    print("\n----------------------------------------")
    print(f"Jumlah calon donor: {len(hasil)}")

    print("\nKelayakan donor darah harus dikonfirmasi")
    print("melalui pemeriksaan petugas kesehatan.")


def menu_donor_darah(data_mahasiswa):

    hasil = rekomendasi_donor(data_mahasiswa)

    if hasil is not None:
        tampilkan_rekomendasi(hasil)

