# -*- coding: utf-8 -*-
"""
Bank soal Tugas dan UAS.

TUGAS berisi KUMPULAN BESAR soal (saat ini 60). Setiap mahasiswa hanya mendapat
JUMLAH_TUGAS soal yang diambil acak dan stabil per NPM, lalu urutannya diacak lagi.
Ini membuat soal jauh lebih sukar bocor dibanding sekadar mengacak urutan.

Format tiap soal: {"q": pertanyaan, "o": [opsi...], "a": indeks_jawaban_benar (mulai 0)}
Dosen bebas menambah/mengubah soal di sini.
"""

DURASI_TUGAS_MENIT = 15   # waktu maksimal pengerjaan Tugas
JUMLAH_TUGAS = 20         # jumlah soal yang diberikan ke tiap mahasiswa

TUGAS = [
    # --- Konsep, definisi, klasifikasi UMKM ---
    {"q": "UMKM di Indonesia diatur secara khusus dalam...",
     "o": ["UU No. 20 Tahun 2008", "UU No. 13 Tahun 2003", "UU No. 8 Tahun 1999"], "a": 0},
    {"q": "Peraturan yang memperbarui kriteria UMKM adalah...",
     "o": ["PP No. 23 Tahun 2018", "PP No. 7 Tahun 2021", "Perpres No. 16 Tahun 2018"], "a": 1},
    {"q": "Berdasarkan omzet, Usaha Mikro memiliki penjualan tahunan sampai dengan...",
     "o": ["Rp15 miliar", "Rp50 miliar", "Rp2 miliar"], "a": 2},
    {"q": "Berdasarkan modal usaha, Usaha Menengah memiliki modal lebih dari...",
     "o": ["Rp5 miliar sampai Rp10 miliar", "Rp1 miliar sampai Rp5 miliar", "Rp10 miliar sampai Rp50 miliar"], "a": 0},
    {"q": "Dua dasar penggolongan UMKM menurut PP No. 7 Tahun 2021 adalah...",
     "o": ["Jumlah karyawan dan aset", "Modal usaha atau omzet tahunan", "Warna dan lokasi usaha"], "a": 1},
    {"q": "Keunggulan khas UMKM dibanding perusahaan besar adalah...",
     "o": ["Modal sangat besar", "Sistem birokrasi yang rumit", "Lincah dan dekat dengan pelanggan"], "a": 2},

    # --- Peran & kontribusi UMKM ---
    {"q": "UMKM menyumbang sekitar berapa persen terhadap PDB nasional?",
     "o": ["Sekitar 60 persen", "Sekitar 20 persen", "Sekitar 5 persen"], "a": 0},
    {"q": "UMKM menyerap sekitar berapa persen tenaga kerja nasional?",
     "o": ["Sekitar 40 persen", "Sekitar 97 persen", "Sekitar 15 persen"], "a": 1},
    {"q": "UMKM disebut bantalan sosial terutama karena...",
     "o": ["Memiliki gedung megah", "Membayar pajak terbesar", "Menyerap sangat banyak tenaga kerja"], "a": 2},
    {"q": "Salah satu produk UMKM yang menembus pasar ekspor adalah...",
     "o": ["Kopi dan kerajinan", "Pesawat terbang", "Reaktor nuklir"], "a": 0},
    {"q": "Peran UMKM dalam ekonomi kerakyatan adalah...",
     "o": ["Memusatkan ekonomi di kota besar", "Menyebarkan kegiatan ekonomi sampai ke desa", "Menghambat distribusi"], "a": 1},

    # --- Karakteristik & permasalahan UMKM ---
    {"q": "Hambatan klasik UMKM yang paling sering muncul adalah...",
     "o": ["Kelebihan modal", "Terlalu banyak tenaga ahli", "Akses pembiayaan terbatas"], "a": 2},
    {"q": "Masalah pencatatan keuangan UMKM umumnya disebabkan...",
     "o": ["Mencampur uang usaha dan pribadi", "Terlalu banyak akuntan", "Sistem ERP yang mahal"], "a": 0},
    {"q": "Salah satu ciri umum manajemen UMKM adalah...",
     "o": ["Struktur organisasi sangat kompleks", "Masih sederhana dan sering dikelola sendiri", "Selalu memakai konsultan asing"], "a": 1},
    {"q": "Tantangan UMKM dalam pemasaran modern adalah...",
     "o": ["Stok terlalu melimpah", "Pelanggan terlalu banyak", "Keterbatasan literasi digital"], "a": 2},

    # --- Regulasi, kebijakan, ekosistem ---
    {"q": "Sistem perizinan usaha online di Indonesia disebut...",
     "o": ["OSS", "ATM", "SPP"], "a": 0},
    {"q": "Nomor Induk Berusaha disingkat...",
     "o": ["NIK", "NIB", "NPM"], "a": 1},
    {"q": "Lembaga yang mengawasi sektor jasa keuangan adalah...",
     "o": ["BMKG", "KPU", "OJK"], "a": 2},
    {"q": "Sertifikat untuk pangan olahan rumahan UMKM adalah...",
     "o": ["PIRT", "SIM", "STNK"], "a": 0},
    {"q": "Sertifikasi yang penting bagi produk pangan agar diterima pasar luas adalah...",
     "o": ["Sertifikat tanah", "Sertifikat Halal", "Sertifikat saham"], "a": 1},
    {"q": "Instansi pemerintah yang membina koperasi dan UMKM adalah...",
     "o": ["Kementerian Perhubungan", "Kementerian Luar Negeri", "Kementerian Koperasi dan UKM"], "a": 2},

    # --- Model bisnis & kewirausahaan ---
    {"q": "Alat satu halaman untuk merancang model bisnis disebut...",
     "o": ["Business Model Canvas", "Neraca saldo", "Struk belanja"], "a": 0},
    {"q": "MVP (Minimum Viable Product) berfungsi untuk...",
     "o": ["Membuka 10 cabang sekaligus", "Menguji ide dengan modal kecil", "Menghindari pelanggan"], "a": 1},
    {"q": "Salah satu dari 9 blok Business Model Canvas adalah...",
     "o": ["Warna logo", "Jumlah follower", "Proposisi nilai"], "a": 2},
    {"q": "Proposisi nilai dalam BMC menjelaskan...",
     "o": ["Masalah yang dipecahkan dan nilai lebih produk", "Gaji pemilik", "Alamat kantor pajak"], "a": 0},
    {"q": "Karakter wirausaha yang sesuai nilai profetik Shiddiq adalah...",
     "o": ["Menipu pelanggan demi laba", "Jujur dalam data dan promosi", "Menyembunyikan cacat produk"], "a": 1},

    # --- Manajemen keuangan sederhana ---
    {"q": "Aturan emas keuangan UMKM adalah...",
     "o": ["Mencampur semua uang", "Tidak mencatat transaksi", "Memisahkan uang usaha dan pribadi"], "a": 2},
    {"q": "Rumus laba yang benar adalah...",
     "o": ["Pendapatan dikurangi biaya", "Pendapatan ditambah biaya", "Biaya dikurangi modal"], "a": 0},
    {"q": "Laporan yang menunjukkan untung atau rugi usaha adalah...",
     "o": ["Surat izin usaha", "Laporan laba rugi", "Kartu nama"], "a": 1},
    {"q": "Margin laba dihitung dari...",
     "o": ["Jumlah karyawan dibagi modal", "Harga beli dikali stok", "Laba dibagi pendapatan dikali 100 persen"], "a": 2},
    {"q": "Arus kas (cash flow) penting karena...",
     "o": ["Memastikan ada uang untuk operasional sehari-hari", "Menambah jumlah pesaing", "Menaikkan pajak"], "a": 0},

    # --- Perencanaan keuangan & pembiayaan ---
    {"q": "BEP dalam unit dihitung dengan rumus...",
     "o": ["Harga jual dikali unit", "Biaya tetap dibagi margin kontribusi per unit", "Modal ditambah utang"], "a": 1},
    {"q": "KUR (Kredit Usaha Rakyat) ditujukan untuk...",
     "o": ["Liburan keluarga", "Membeli barang mewah", "Usaha produktif dan layak"], "a": 2},
    {"q": "Margin kontribusi per unit adalah...",
     "o": ["Harga jual dikurangi biaya variabel per unit", "Total biaya dikali unit", "Modal dikurangi pajak"], "a": 0},
    {"q": "Pada titik BEP, kondisi usaha adalah...",
     "o": ["Untung besar", "Tidak untung dan tidak rugi", "Pasti bangkrut"], "a": 1},
    {"q": "Sumber pembiayaan formal bagi UMKM antara lain...",
     "o": ["Pinjaman rentenir", "Arisan keluarga saja", "Bank dan lembaga keuangan mikro"], "a": 2},

    # --- Pemasaran konvensional ---
    {"q": "Empat unsur marketing mix (4P) adalah...",
     "o": ["Product, Price, Place, Promotion", "Plan, Pray, Push, Profit", "People, Power, Phone, Photo"], "a": 0},
    {"q": "Segmentasi pasar berarti...",
     "o": ["Menjual ke semua orang tanpa pilih", "Membagi pasar menjadi kelompok yang lebih spesifik", "Menutup usaha"], "a": 1},
    {"q": "Strategi penetapan harga berbasis biaya disebut...",
     "o": ["Harga acak", "Harga gratis", "Cost-plus pricing"], "a": 2},
    {"q": "Branding bagi UMKM berguna untuk...",
     "o": ["Membentuk citra dan kepercayaan pelanggan", "Menaikkan pajak", "Mengurangi kualitas"], "a": 0},

    # --- Pemasaran digital & e-commerce ---
    {"q": "ROAS dalam iklan digital mengukur...",
     "o": ["Jumlah follower", "Pendapatan dibanding biaya iklan", "Lama menonton video"], "a": 1},
    {"q": "Marketplace adalah...",
     "o": ["Pasar tradisional offline saja", "Buku catatan kas", "Platform jual beli daring seperti toko online"], "a": 2},
    {"q": "Konten pemasaran yang efektif di media sosial sebaiknya...",
     "o": ["Relevan dan menarik bagi target pasar", "Selalu menyembunyikan harga", "Tidak punya tujuan"], "a": 0},
    {"q": "Konversi (conversion) dalam pemasaran digital berarti...",
     "o": ["Jumlah klik iklan saja", "Pengunjung yang berubah menjadi pembeli", "Banyaknya komentar negatif"], "a": 1},
    {"q": "Keunggulan e-commerce bagi UMKM adalah...",
     "o": ["Biaya sewa toko fisik makin mahal", "Pasar makin sempit", "Menjangkau pasar lebih luas tanpa batas wilayah"], "a": 2},

    # --- Manajemen produksi & operasi ---
    {"q": "HPP adalah singkatan dari...",
     "o": ["Harga Pokok Produksi", "Harga Pasar Pesaing", "Hasil Penjualan Pribadi"], "a": 0},
    {"q": "Tiga komponen utama HPP adalah...",
     "o": ["Pajak, bunga, dividen", "Bahan baku, tenaga kerja, overhead", "Iklan, gaji direksi, sewa gudang impor"], "a": 1},
    {"q": "Pengendalian mutu (quality control) bertujuan...",
     "o": ["Menambah cacat produk", "Memperlambat produksi", "Menjaga produk sesuai standar"], "a": 2},
    {"q": "Manajemen persediaan yang baik mencegah...",
     "o": ["Kehabisan stok atau penumpukan barang", "Pelanggan datang", "Produk laku"], "a": 0},
    {"q": "Efisiensi produksi berarti...",
     "o": ["Memboroskan bahan baku", "Menghasilkan output maksimal dengan sumber daya minimal", "Menambah biaya tanpa hasil"], "a": 1},

    # --- Manajemen SDM ---
    {"q": "Pengembangan kapasitas pelaku UMKM dapat dilakukan lewat...",
     "o": ["Mengurangi pelatihan", "Melarang belajar", "Pelatihan dan pendampingan"], "a": 2},
    {"q": "Pembagian tugas yang jelas dalam usaha berguna untuk...",
     "o": ["Meningkatkan efektivitas kerja", "Membuat bingung", "Menambah konflik"], "a": 0},
    {"q": "Motivasi karyawan UMKM dapat ditingkatkan dengan...",
     "o": ["Mengabaikan kesejahteraan", "Penghargaan dan lingkungan kerja yang baik", "Memotong upah sepihak"], "a": 1},

    # --- Inovasi & pengembangan ---
    {"q": "Inovasi produk pada UMKM dapat berupa...",
     "o": ["Menurunkan kualitas", "Meniru tanpa izin", "Varian rasa, kemasan, atau layanan baru"], "a": 2},
    {"q": "Tujuan utama inovasi bagi UMKM adalah...",
     "o": ["Meningkatkan daya saing dan nilai tambah", "Menghabiskan modal", "Mengurangi pelanggan"], "a": 0},
    {"q": "Diferensiasi produk berarti...",
     "o": ["Membuat produk persis sama dengan pesaing", "Membuat produk berbeda dan punya keunikan", "Menghapus semua fitur"], "a": 1},

    # --- Digitalisasi & go global ---
    {"q": "Transformasi digital UMKM antara lain ditandai dengan...",
     "o": ["Menolak teknologi", "Kembali ke pencatatan manual total", "Pemanfaatan aplikasi dan pembayaran digital"], "a": 2},
    {"q": "UMKM go global berarti...",
     "o": ["Menembus pasar internasional", "Menutup usaha", "Hanya melayani satu desa"], "a": 0},
    {"q": "Pembayaran digital yang umum dipakai UMKM adalah...",
     "o": ["Barter batu", "QRIS dan dompet digital", "Cek mundur 10 tahun"], "a": 1},

    # --- Proposal & SWOT ---
    {"q": "Analisis SWOT terdiri dari...",
     "o": ["Sale, Win, Open, Top", "Stok, Warna, Order, Toko", "Strength, Weakness, Opportunity, Threat"], "a": 2},
    {"q": "Rekomendasi dalam proposal pengembangan UMKM sebaiknya berdasar...",
     "o": ["Data dan temuan lapangan", "Perasaan semata", "Tebakan acak"], "a": 0},
    {"q": "Inti dari pitch 60 detik adalah menyampaikan...",
     "o": ["Riwayat hidup lengkap", "Masalah, solusi, dan kebutuhan dana", "Daftar semua teman"], "a": 1},
]

# ====================== UAS ======================
# Soal UAS diisi oleh dosen. Selama UAS kosong, menu UAS menampilkan
# pesan "belum dibuka". JUMLAH_UAS: bila ingin mengambil sebagian dari pool,
# isi angka; bila None, semua soal pada list UAS dipakai.
DURASI_UAS_MENIT = 90
JUMLAH_UAS = None

UAS = [
    # Contoh format, hapus tanda komentar dan isi saat soal sudah siap:
    # {"q": "Pertanyaan UAS...", "o": ["A", "B", "C", "D"], "a": 0},
]
