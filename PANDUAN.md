# Panduan Aplikasi Pembelajaran Ekonomi UMKM

Aplikasi web pembelajaran untuk mata kuliah **Ekonomi UMKM**, Prodi S1 Manajemen,
FEB Universitas Muhammadiyah Metro. Dosen: **Ardiansyah Japlani, S.E., M.B.A.**

Dibangun dengan Streamlit. Berisi materi 14 pertemuan, kuis tiap pertemuan,
9 jenis simulasi interaktif, Tugas 20 soal (anti-AI, 15 menit), dan menu UAS.

---

## 1. Isi folder

```
ekonomi-umkm-streamlit/
├── app.py                      Beranda
├── content.py                  Materi + kuis tiap pertemuan (boleh diedit)
├── bank_soal.py                Bank soal Tugas (60+, ambil 20 acak) + UAS
├── simulasi.py                 Mesin 9 simulasi interaktif (+ studi kasus)
├── studi_kasus.py              Profil UMKM nyata Metro/Lampung (boleh diedit)
├── ujian.py                    Mesin ujian Tugas/UAS (timer, anti-contek, acak)
├── storage.py                  Nilai ke Sheet, unggah file, rekap dashboard
├── utils.py                    Tema, identitas, aksesibilitas, PDF + QR
├── apps_script.gs              Skrip untuk ditempel ke Google Apps Script
├── requirements.txt
├── .streamlit/
│   ├── config.toml             Tema warna
│   └── secrets.toml.example    Contoh secrets
└── pages/
    ├── 1_📚_Materi_dan_Kuis.py
    ├── 2_🧪_Simulasi_Interaktif.py
    ├── 3_📝_Tugas_Pilihan_Ganda.py
    ├── 4_🎓_UAS.py
    ├── 5_📖_RPS_dan_Tentang.py    (termasuk dashboard dosen)
    └── 6_📦_Proyek_Kelompok.py
```

## Fitur lanjutan

- **Sertifikat ber-QR.** PDF bukti nilai memuat kode verifikasi + QR. Dosen
  memindai QR untuk memeriksa keaslian ke sistem (token dihitung dari salt rahasia).
  Agar verifikasi cocok, `VERIFIKASI_SALT` di Streamlit harus sama dengan `SALT`
  di `apps_script.gs`.
- **Studi kasus lokal.** Di halaman Simulasi, mahasiswa bisa mengisi angka otomatis
  dari profil UMKM nyata (keripik, kopi, konveksi, katering, kerajinan). Edit di
  `studi_kasus.py`.
- **Proyek kelompok.** Halaman khusus untuk identitas proyek, unggah proposal,
  dan penilaian mandiri lewat rubrik resmi. Data + file dikirim ke Drive/Sheet.
  Atur `FOLDER_ID` di `apps_script.gs` agar file masuk ke folder Drive Anda.
- **Dashboard dosen.** Di halaman RPS & Tentang, masukkan PIN untuk melihat rata-rata
  nilai per kegiatan, sebaran nilai, dan 10 soal tersulit. Data diambil langsung
  dari Google Sheet (atau cadangan lokal). `DOSEN_PIN` harus sama dengan `PIN` di skrip.
- **Tugas per pertemuan.** Setiap pertemuan punya bank soal Tugas sendiri (field
  `tugas` di `content.py`, 12 soal per pertemuan). Tiap mahasiswa menerima 10 soal
  acak yang stabil per NPM. Atur jumlah di `JUMLAH_TUGAS_PER_PERTEMUAN` (`content.py`).
- **Kunci jawaban disembunyikan.** Setelah Tugas/UAS selesai, mahasiswa hanya melihat
  nilai; kunci dan rincian jawaban tidak ditampilkan maupun dimuat di PDF.
- **Aksesibilitas.** Panel di sidebar untuk memperbesar teks, kontras tinggi, dan
  mode hemat data (menyembunyikan grafik berat untuk sinyal lemah).

---

## 2. Menjalankan di laptop (uji coba)

Butuh Python 3.10+.

```powershell
cd "ekonomi-umkm-streamlit"
pip install -r requirements.txt
streamlit run app.py
```

Browser akan terbuka di `http://localhost:8501`.

---

## 3. Menghubungkan Penyimpanan Nilai (Google Apps Script)

Tujuan: setiap nilai Tugas/UAS otomatis masuk ke Google Sheet di Drive Anda.

1. Buat **Google Sheet baru** di dalam folder Drive Anda
   (folder: https://drive.google.com/drive/folders/1-_wo3zeCscLmyQl1B3H69WuAY6H_bBBA ).
   Salin **ID Sheet** dari URL-nya.
2. Buka https://script.google.com lalu **New project**.
3. Hapus isi bawaan, tempel seluruh isi `apps_script.gs`.
4. Ganti `SHEET_ID` dengan ID Sheet Anda. Simpan.
5. Klik **Deploy > New deployment > Web app**.
   - *Execute as:* Me
   - *Who has access:* Anyone
6. Salin **Web app URL** yang muncul.
7. Tempel URL itu ke secrets aplikasi (lihat bagian 4).

Selesai. Saat mahasiswa menekan **Selesai**, nilainya langsung tercatat di Sheet Anda.
Jika koneksi gagal, nilai tetap aman tercatat di file cadangan lokal dan tampil di
Panel Dosen pada halaman RPS & Tentang.

---

## 4. Deploy online ke Streamlit Community Cloud (lewat GitHub)

1. Buat repository GitHub baru, unggah seluruh isi folder `ekonomi-umkm-streamlit`.
   (File `.streamlit/secrets.toml` JANGAN diunggah, sudah diabaikan di `.gitignore`.)
2. Buka https://share.streamlit.io lalu **New app**, pilih repo dan file `app.py`.
3. Pada **Advanced settings > Secrets**, tempel:

   ```toml
   APPS_SCRIPT_URL = "https://script.google.com/macros/s/XXXX/exec"
   DOSEN_PIN = "ganti-pin-anda"
   VERIFIKASI_SALT = "ganti-salt-rahasia-anda"
   ```

   Pastikan `DOSEN_PIN` sama dengan `PIN`, dan `VERIFIKASI_SALT` sama dengan `SALT`
   di `apps_script.gs`. Bila keduanya tidak sama, dashboard dan verifikasi QR tidak cocok.

4. Klik **Deploy**. Bagikan link ke mahasiswa.

---

## 5. Mengubah / menambah soal

- **Materi, kuis, dan Tugas tiap pertemuan:** semua di `content.py`. Setiap pertemuan
  punya field `baca` (materi), `kuis` (latihan), dan `tugas` (soal dinilai, per pertemuan).
- **Soal UAS:** isi daftar `UAS` di `bank_soal.py`. Selama kosong, menu UAS
  menampilkan pesan "belum dibuka".
- **Format tiap soal** (Tugas maupun UAS):
  ```python
  {"q": "Pertanyaan ...", "o": ["opsi A", "opsi B", "opsi C", "opsi D"], "a": 0}
  ```
  `"a"` adalah indeks jawaban benar (mulai dari 0).
- **Durasi & jumlah soal Tugas:** ubah `DURASI_TUGAS_MENIT` dan
  `JUMLAH_TUGAS_PER_PERTEMUAN` di `content.py`. Durasi UAS di `bank_soal.py`.

---

## 6. Catatan jujur soal "anti-AI"

Aplikasi menerapkan penghalang praktis: wajib isi identitas, soal & opsi diacak
per NPM, hitung mundur tanpa perpanjangan, auto-kumpul saat waktu habis, serta
salin/klik-kanan/paste dinonaktifkan selama ujian. Tidak ada aplikasi web yang
sepenuhnya mustahil disiasati (mis. mahasiswa mengetik ulang soal di perangkat
lain). Karena itu fitur ini sebaiknya dilengkapi pengawasan dan, bila perlu,
ujian di kelas. Sistem ini menyulitkan kecurangan, bukan menjaminnya mustahil.
