from datetime import date, datetime, timedelta
from typing import Any, Dict, List, Optional

FORMAT_TANGGAL = "%d-%m-%Y"


def ambil_tanggal_hari_ini() -> date:
    return date.today()


def konversi_string_tanggal(tanggal_str: str) -> date:
    return datetime.strptime(tanggal_str, FORMAT_TANGGAL).date()


def konstruksi_tanggal(hari: int, bulan: int, tahun: int) -> date:
    try:
        return date(tahun, bulan, hari)
    except ValueError:
        if bulan == 2 and hari == 29:
            return date(tahun, 2, 28)
        raise


def ulang_tahun_berikutnya(tanggal_lahir: date, hari_ini: date) -> date:
    ultah_tahun_ini = konstruksi_tanggal(
        tanggal_lahir.day, tanggal_lahir.month, hari_ini.year
    )
    if ultah_tahun_ini < hari_ini:
        return konstruksi_tanggal(
            tanggal_lahir.day, tanggal_lahir.month, hari_ini.year + 1
        )
    return ultah_tahun_ini


def hitung_selisih_hari(tanggal_awal: date, tanggal_akhir: date) -> int:
    return (tanggal_akhir - tanggal_awal).days


def identifikasi_ulang_tahun(
    data_mahasiswa: List[Dict[str, Any]],
    hari_ini: Optional[date] = None,
    rentang_hari: int = 14,
) -> List[Dict[str, Any]]:
    tanggal_acuan = hari_ini if hari_ini is not None else ambil_tanggal_hari_ini()
    hasil: List[Dict[str, Any]] = []

    for biodata in data_mahasiswa:
        tgl_lahir = konversi_string_tanggal(biodata["tanggal_lahir"])
        ultah_berikutnya = ulang_tahun_berikutnya(tgl_lahir, tanggal_acuan)
        selisih_hari = hitung_selisih_hari(tanggal_acuan, ultah_berikutnya)
        usia_berikutnya = ultah_berikutnya.year - tgl_lahir.year

        if 0 <= selisih_hari <= rentang_hari:
            hasil.append(
                {
                    "nim": biodata["nim"],
                    "nama": biodata["nama"],
                    "tanggal_lahir": tgl_lahir.strftime(FORMAT_TANGGAL),
                    "ulang_tahun_berikutnya": ultah_berikutnya.strftime(FORMAT_TANGGAL),
                    "selisih_hari": selisih_hari,
                    "usia_berikutnya": usia_berikutnya,
                }
            )

    hasil.sort(key=lambda item: item["selisih_hari"])
    return hasil


def ulang_tahun_mendatang(
    data_mahasiswa: List[Dict[str, Any]],
    hari_ini: Optional[date] = None,
    rentang_hari: int = 14,
) -> None:
    tanggal_acuan = hari_ini if hari_ini is not None else ambil_tanggal_hari_ini()
    tanggal_akhir = tanggal_acuan + timedelta(days=rentang_hari)
    daftar_ultah = identifikasi_ulang_tahun(data_mahasiswa, tanggal_acuan, rentang_hari)

    print("="*3 +"SIAPA YANG AKAN ULANG TAHUN?" + "="*3)
    print(f"\nTanggal Hari Ini : {tanggal_acuan.strftime(FORMAT_TANGGAL)}")
    print(
        f"Periode          : {tanggal_acuan.strftime(FORMAT_TANGGAL)} "
        f"s.d. {tanggal_akhir.strftime(FORMAT_TANGGAL)}\n"
    )
    print("-" * 40)

    if not daftar_ultah:
        print("tidak ada yang berulang tahun 14 hari ke depan")
        print("=" * 40)
        return


    for mhs in daftar_ultah:
        sisa_hari = mhs["selisih_hari"]
        sisa_waktu = "Hari ini!" if sisa_hari == 0 else f"{sisa_hari} hari lagi"

        print(f"NIM                    : {mhs['nim']}")
        print(f"Nama                   : {mhs['nama']}")
        print(f"Tanggal Lahir          : {mhs['tanggal_lahir']}")
        print(f"Ulang Tahun Berikutnya : {mhs['ulang_tahun_berikutnya']}")
        print(f"Usia Berikutnya        : {mhs['usia_berikutnya']} tahun")
        print(f"Sisa Waktu             : {sisa_waktu}\n")
    print(f"Jumlah Mahasiswa yang Berulang Tahun : {len(daftar_ultah)} orang")
    print("-" * 40)
