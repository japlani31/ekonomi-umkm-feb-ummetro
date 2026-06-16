# -*- coding: utf-8 -*-
"""
Studi kasus UMKM nyata khas Metro & Lampung.

Dipakai untuk mengisi otomatis angka pada simulasi (klasifikasi, laba rugi, BEP,
harga, iklan, HPP) agar terasa kontekstual, bukan angka kosong. Dosen bebas
menambah atau mengganti profil di sini. Angka bersifat ilustratif untuk latihan.
"""

KASUS = [
    {
        "id": "keripik",
        "nama": "Keripik Pisang 'Bu Sari'",
        "kota": "Metro, Lampung",
        "sektor": "Pangan olahan (mikro)",
        "narasi": ("Usaha rumahan keripik pisang yang dijual di toko oleh-oleh dan marketplace. "
                   "Sudah punya PIRT, sedang mengurus sertifikat Halal. Kendala utama: modal "
                   "untuk mesin pengiris dan kemasan yang menarik."),
        # klasifikasi
        "modal": 90_000_000, "omzet": 480_000_000,
        # laba rugi (per bulan)
        "pendapatan": 28_000_000, "bahan": 11_000_000, "gaji": 4_000_000,
        "sewa": 1_500_000, "promosi": 1_200_000, "lain": 800_000,
        # bep
        "harga": 18_000, "biaya_var": 10_500, "biaya_tetap": 5_500_000,
        # harga
        "hpp": 10_500, "markup": 60, "harga_pesaing": 20_000,
        # iklan
        "budget": 1_500_000, "cpc": 900, "konversi": 4.0, "aov": 55_000,
        # hpp produksi
        "bahan_total": 6_000_000, "tk": 2_500_000, "overhead": 1_200_000, "unit": 1_200,
    },
    {
        "id": "kopi",
        "nama": "Kopi Robusta 'Lampung Sekepal'",
        "kota": "Lampung Barat",
        "sektor": "Minuman & biji kopi (kecil)",
        "narasi": ("Pengolah biji kopi robusta yang menjual bubuk kemasan dan melayani kafe. "
                   "Mulai menembus ekspor lewat agregator. Kendala: konsistensi mutu dan arus kas "
                   "saat musim panen."),
        "modal": 1_800_000_000, "omzet": 6_500_000_000,
        "pendapatan": 120_000_000, "bahan": 60_000_000, "gaji": 18_000_000,
        "sewa": 8_000_000, "promosi": 5_000_000, "lain": 4_000_000,
        "harga": 85_000, "biaya_var": 55_000, "biaya_tetap": 30_000_000,
        "hpp": 55_000, "markup": 45, "harga_pesaing": 90_000,
        "budget": 5_000_000, "cpc": 1_500, "konversi": 2.5, "aov": 150_000,
        "bahan_total": 40_000_000, "tk": 12_000_000, "overhead": 8_000_000, "unit": 800,
    },
    {
        "id": "konveksi",
        "nama": "Konveksi & Bordir 'Mitra Jaya'",
        "kota": "Metro Timur",
        "sektor": "Tekstil & konveksi (kecil)",
        "narasi": ("Konveksi seragam sekolah dan kaos komunitas. Mengerjakan pesanan partai besar. "
                   "Kendala: pembiayaan untuk menambah mesin jahit dan modal kerja saat pesanan menumpuk."),
        "modal": 750_000_000, "omzet": 2_400_000_000,
        "pendapatan": 65_000_000, "bahan": 32_000_000, "gaji": 15_000_000,
        "sewa": 4_000_000, "promosi": 2_000_000, "lain": 2_500_000,
        "harga": 75_000, "biaya_var": 48_000, "biaya_tetap": 18_000_000,
        "hpp": 48_000, "markup": 55, "harga_pesaing": 80_000,
        "budget": 2_500_000, "cpc": 1_200, "konversi": 3.0, "aov": 250_000,
        "bahan_total": 25_000_000, "tk": 14_000_000, "overhead": 5_000_000, "unit": 500,
    },
    {
        "id": "katering",
        "nama": "Katering Sehat 'Dapur Bunda'",
        "kota": "Metro Pusat",
        "sektor": "Jasa boga (mikro)",
        "narasi": ("Katering harian dan nasi kotak untuk kantor dan acara. Pemasaran lewat WhatsApp "
                   "dan Instagram. Kendala: pencatatan keuangan masih bercampur dengan uang pribadi."),
        "modal": 60_000_000, "omzet": 360_000_000,
        "pendapatan": 22_000_000, "bahan": 12_000_000, "gaji": 3_500_000,
        "sewa": 1_200_000, "promosi": 700_000, "lain": 600_000,
        "harga": 25_000, "biaya_var": 16_000, "biaya_tetap": 4_000_000,
        "hpp": 16_000, "markup": 55, "harga_pesaing": 27_000,
        "budget": 800_000, "cpc": 700, "konversi": 5.0, "aov": 120_000,
        "bahan_total": 9_000_000, "tk": 3_000_000, "overhead": 1_000_000, "unit": 900,
    },
    {
        "id": "kerajinan",
        "nama": "Kerajinan Anyaman 'Rotan Indah'",
        "kota": "Lampung Selatan",
        "sektor": "Kerajinan tangan (mikro)",
        "narasi": ("Pengrajin tas dan perabot anyaman rotan/pandan. Produk diminati pasar wisata dan "
                   "mulai dijual daring. Kendala: kapasitas produksi terbatas dan branding belum kuat."),
        "modal": 45_000_000, "omzet": 210_000_000,
        "pendapatan": 16_000_000, "bahan": 6_500_000, "gaji": 3_000_000,
        "sewa": 900_000, "promosi": 900_000, "lain": 500_000,
        "harga": 120_000, "biaya_var": 70_000, "biaya_tetap": 3_500_000,
        "hpp": 70_000, "markup": 70, "harga_pesaing": 135_000,
        "budget": 1_000_000, "cpc": 1_000, "konversi": 3.5, "aov": 180_000,
        "bahan_total": 5_000_000, "tk": 2_800_000, "overhead": 900_000, "unit": 120,
    },
]


def daftar():
    return {f"{k['nama']} ({k['kota']})": k for k in KASUS}


def kosong():
    """Nilai default ketika mahasiswa memilih 'tanpa studi kasus'."""
    return {}
