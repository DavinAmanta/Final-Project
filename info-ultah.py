from datetime import date, datetime, timedelta
from typing import Dict, List, Optional

FORMAT_TANGGAL = "%d-%m-%Y"


def ambil_tanggal_hari_ini() -> date:
    """Mengambil tanggal saat ini secara otomatis dari sistem komputer."""
    return date.today()


def konversi_string_tanggal(tanggal_str: str) -> date:
    """Mengonversi string tanggal berformat 'DD-MM-YYYY' menjadi objek date."""
    return datetime.strptime(tanggal_str, FORMAT_TANGGAL).date()


def konstruksi_tanggal(hari: int, bulan: int, tahun: int) -> date:
    """
    Mengkonstruksi objek date dari hari, bulan, dan tahun.
    Jika tanggal lahir adalah 29 Februari pada tahun nonkabisat,
    otomatis dialihkan ke 28 Februari.
    """
    try:
        return date(tahun, bulan, hari)
    except ValueError:
        if bulan == 2 and hari == 29:
            return date(tahun, 2, 28)
        raise


def ulang_tahun_berikutnya(tanggal_lahir: date, hari_ini: date) -> date:
    """
    Menentukan tanggal dan tahun ulang tahun berikutnya berdasarkan tanggal hari ini.
    Jika ulang tahun di tahun berjalan sudah terlewat, tahun ditambah 1
    sehingga rentang lintas tahun (misal Desember ke Januari) tetap terdeteksi.
    """
    ultah_tahun_ini = konstruksi_tanggal(
        tanggal_lahir.day, tanggal_lahir.month, hari_ini.year
    )
    if ultah_tahun_ini < hari_ini:
        return konstruksi_tanggal(
            tanggal_lahir.day, tanggal_lahir.month, hari_ini.year + 1
        )
    return ultah_tahun_ini


def hitung_selisih_hari(tanggal_awal: date, tanggal_akhir: date) -> int:
    """Menghitung selisih hari antara dua tanggal."""
    return (tanggal_akhir - tanggal_awal).days


def identifikasi_ulang_tahun(
    data_mahasiswa: Dict[str, Dict[str, str]],
    hari_ini: Optional[date] = None,
    rentang_hari: int = 14,
) -> List[Dict[str, object]]:
    tanggal_acuan = hari_ini if hari_ini is not None else ambil_tanggal_hari_ini()
    hasil: List[Dict[str, object]] = []

    for nim, biodata in data_mahasiswa.items():
        tgl_lahir = konversi_string_tanggal(biodata["tanggal_lahir"])
        ultah_berikutnya = ulang_tahun_berikutnya(tgl_lahir, tanggal_acuan)
        selisih_hari = hitung_selisih_hari(tanggal_acuan, ultah_berikutnya)
        usia_berikutnya = ultah_berikutnya.year - tgl_lahir.year

        if 0 <= selisih_hari <= rentang_hari:
            hasil.append(
                {
                    "nim": nim,
                    "nama": biodata["nama"],
                    "tanggal_lahir": tgl_lahir.strftime(FORMAT_TANGGAL),
                    "ulang_tahun_berikutnya": ultah_berikutnya.strftime(FORMAT_TANGGAL),
                    "selisih_hari": selisih_hari,  # Tetap dipertahankan untuk sort & tampilan
                    "usia_berikutnya": usia_berikutnya,
                }
            )

    hasil.sort(key=lambda item: item["selisih_hari"])
    return hasil


def ulang_tahun_mendatang(
    data_mahasiswa: Dict[str, Dict[str, str]],
    hari_ini: Optional[date] = None,
    rentang_hari: int = 14,
) -> None:
    tanggal_acuan = hari_ini if hari_ini is not None else ambil_tanggal_hari_ini()
    tanggal_akhir = tanggal_acuan + timedelta(days=rentang_hari)
    daftar_ultah = identifikasi_ulang_tahun(data_mahasiswa, tanggal_acuan, rentang_hari)

    print("="*3 + "  Siapa yang Akan Berulang Tahun?  " + "="*3 )
    print(f"\nTanggal Hari Ini : {tanggal_acuan.strftime(FORMAT_TANGGAL)}")
    print(
        f"Periode          : {tanggal_acuan.strftime(FORMAT_TANGGAL)} "
        f"s.d. {tanggal_akhir.strftime(FORMAT_TANGGAL)}\n"
    )
    print("-" * 40)

    if not daftar_ultah:
        print("tidak ada yang berulang tahun dalam 14 hari ke depan")
        print("=" * 40)
        return
    hitung_mahasiswa = 0
    for mhs in daftar_ultah:
        hitung_mahasiswa += 1
        sisa_hari = mhs["selisih_hari"]
        sisa_waktu = "Hari ini!" if sisa_hari == 0 else f"{sisa_hari} hari lagi"

        print(f"NIM                    : {mhs['nim']}")
        print(f"Nama                   : {mhs['nama']}")
        print(f"Tanggal Lahir          : {mhs['tanggal_lahir']}")
        print(f"Ulang Tahun Berikutnya : {mhs['ulang_tahun_berikutnya']}")
        print(f"Usia Berikutnya        : {mhs['usia_berikutnya']} tahun")
        print(f"Sisa Waktu             : {sisa_waktu}")
        print(" ")
        
    print(f"Jumlah yang berulang tahun : {hitung_mahasiswa} mahasiswa")
    print("-" * 40)