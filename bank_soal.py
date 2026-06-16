# -*- coding: utf-8 -*-
"""
Bank soal UAS.

Catatan: soal TUGAS kini berada PER PERTEMUAN di content.py (field "tugas"),
bukan lagi di sini. File ini khusus untuk UAS.

Format tiap soal: {"q": pertanyaan, "o": [opsi...], "a": indeks_jawaban_benar (mulai 0)}

Cara mengisi UAS:
- Isi daftar UAS di bawah dengan soal-soal pilihan ganda.
- Selama UAS kosong, menu UAS menampilkan pesan "belum dibuka".
- JUMLAH_UAS: bila ingin tiap mahasiswa hanya menerima sebagian soal acak dari
  kumpulan, isi angkanya (mis. 40). Bila None, semua soal pada list UAS dipakai.
"""

DURASI_UAS_MENIT = 90
JUMLAH_UAS = None

UAS = [
    # Contoh format, hapus tanda komentar dan isi saat soal sudah siap:
    # {"q": "Pertanyaan UAS...", "o": ["A", "B", "C", "D"], "a": 0},
]
