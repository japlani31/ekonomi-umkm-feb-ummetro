# -*- coding: utf-8 -*-
"""
Materi pembelajaran Ekonomi UMKM (14 pertemuan).

Setiap pertemuan berisi:
- baca   : materi bacaan komprehensif (markdown)
- kuis   : latihan singkat tidak dinilai (formatif)
- tugas  : soal pilihan ganda DINILAI, khusus pertemuan ini
- sim    : jenis simulasi interaktif

Sumber: RPS Ekonomi UMKM, Prodi S1 Manajemen, FEB Universitas Muhammadiyah Metro.
Dosen: Ardiansyah Japlani, S.E., M.B.A.
"""

DURASI_TUGAS_MENIT = 15        # waktu maksimal pengerjaan Tugas per pertemuan
JUMLAH_TUGAS_PER_PERTEMUAN = 10  # jumlah soal yang diberikan (diacak per NPM)

PROF = {
    "shiddiq": {"ic": "🕊️", "nm": "Shiddiq", "desc": "Jujur dalam data, promosi, dan laporan"},
    "amanah": {"ic": "🤝", "nm": "Amanah", "desc": "Dapat dipercaya mengelola uang dan janji usaha"},
    "fathonah": {"ic": "💡", "nm": "Fathonah", "desc": "Cerdas menganalisis dan mengambil keputusan"},
    "tabligh": {"ic": "📣", "nm": "Tabligh", "desc": "Mampu menyampaikan dan mempresentasikan"},
}

CPMK = {
    1: "Konsep, karakteristik, dan peran UMKM dalam perekonomian nasional",
    2: "Lingkungan bisnis, regulasi, dan ekosistem UMKM di Indonesia",
    3: "Manajemen usaha, keuangan, pemasaran, dan SDM UMKM",
    4: "Strategi pengembangan, inovasi, dan digitalisasi UMKM",
}

PERTEMUAN = [
    # ===================================================================== P1
    {
        "id": 1, "cpmk": 1, "prof": "fathonah",
        "judul": "Konsep, Definisi & Klasifikasi UMKM",
        "sub": "Sub-CPMK 1 · Mampu menjelaskan konsep, definisi, dan klasifikasi UMKM",
        "ayat": "QS Al-Jumuah: 10",
        "ayat_text": "Apabila salat telah ditunaikan, bertebaranlah kamu di muka bumi dan carilah karunia Allah. Bekerja dan berwirausaha yang halal adalah bagian dari ibadah.",
        "sim": "klasifikasi",
        "baca": """
### Pengantar: kenapa kita belajar UMKM?

Coba lihat sekeliling kampus: warung kopi, fotokopi, laundry, penjual seblak, sampai
toko online milik teman sendiri. Hampir semuanya UMKM. Mata kuliah ini mengajak kamu
memahami denyut ekonomi yang paling dekat dengan kehidupan sehari-hari, sekaligus paling
besar perannya bagi Indonesia.

### Apa itu UMKM?

UMKM adalah singkatan dari **Usaha Mikro, Kecil, dan Menengah**: usaha produktif milik
perorangan atau badan usaha yang memenuhi kriteria tertentu. UMKM berbeda dari usaha
besar bukan hanya soal ukuran, tetapi juga cara mengelola, sumber modal, dan jangkauan
pasarnya.

**Dasar hukum.** Definisi resmi diatur dalam **UU No. 20 Tahun 2008 tentang UMKM**,
kemudian kriterianya diperbarui melalui **PP No. 7 Tahun 2021**. Pembaruan ini lahir
karena nilai ekonomi berubah dari waktu ke waktu, sehingga batas modal dan omzet pun
disesuaikan agar tetap relevan.

### Kriteria klasifikasi (PP No. 7 Tahun 2021)

Pemerintah menggolongkan UMKM berdasarkan **modal usaha** (di luar tanah dan bangunan
tempat usaha) atau **hasil penjualan tahunan (omzet)**.

**Berdasarkan modal usaha:**
- Usaha Mikro: modal sampai dengan Rp1 miliar
- Usaha Kecil: modal lebih dari Rp1 miliar sampai Rp5 miliar
- Usaha Menengah: modal lebih dari Rp5 miliar sampai Rp10 miliar

**Berdasarkan omzet tahunan:**
- Usaha Mikro: sampai Rp2 miliar
- Usaha Kecil: lebih dari Rp2 miliar sampai Rp15 miliar
- Usaha Menengah: lebih dari Rp15 miliar sampai Rp50 miliar

Jika sebuah usaha melewati batas menengah, ia digolongkan sebagai **Usaha Besar** dan
keluar dari kategori UMKM.

### Tipologi UMKM di Indonesia

Tidak semua UMKM sama. Para ahli (antara lain Tambunan) membedakan beberapa tipe:
- **Usaha bertahan hidup (survival)**: sekadar menyambung hidup, contohnya pedagang
  asongan dan warung sangat kecil.
- **Usaha mikro keluarga**: dikelola bersama anggota keluarga, sudah mulai menata.
- **Usaha berorientasi pertumbuhan**: punya niat dan strategi untuk membesar, sudah
  berpikir soal merek, pasar, dan modal.

### Beda UMKM dengan usaha besar

| Aspek | UMKM | Usaha Besar |
|---|---|---|
| Modal | Terbatas | Besar dan beragam |
| Manajemen | Sering sederhana, dikelola sendiri | Terstruktur, banyak divisi |
| Pengambilan keputusan | Cepat dan lincah | Lebih lambat, banyak prosedur |
| Kedekatan dengan pelanggan | Sangat dekat | Cenderung jauh |

### Mini-kasus

Bu Sari membuka usaha keripik pisang di Metro dengan modal Rp90 juta dan omzet setahun
sekitar Rp480 juta. Karena modal dan omzetnya masih di bawah batas, usahanya tergolong
**Usaha Mikro**. Status ini penting: ia berhak atas program bantuan mikro, tarif pajak
final yang ringan, dan skema KUR mikro.

### Tips praktis

- Hitung modal dan omzet usahamu, lalu cek masuk golongan mana.
- Golongan menentukan jenis bantuan, pajak, dan pembiayaan yang sesuai.
- Jangan minder dengan kata "mikro": justru di sinilah peluang pertumbuhan terbesar.

> Nilai profetik (Fathonah): wirausaha yang cerdas paham betul posisi usahanya, agar
> bisa memilih strategi, bantuan, dan pembiayaan yang tepat sasaran.
""",
        "kuis": [
            {"q": "UMKM pertama kali diatur secara khusus dalam undang-undang nomor berapa?",
             "o": ["UU No. 20 Tahun 2008", "UU No. 11 Tahun 2020", "UU No. 40 Tahun 2007"], "a": 0},
            {"q": "Dua dasar penggolongan UMKM menurut peraturan adalah...",
             "o": ["Warna dan logo", "Modal usaha atau omzet tahunan", "Jumlah karyawan dan media sosial"], "a": 1},
            {"q": "Peraturan yang memperbarui kriteria UMKM adalah...",
             "o": ["PP No. 7 Tahun 2021", "Perpres No. 2 Tahun 2015", "Permendag No. 50"], "a": 0},
            {"q": "Keunggulan khas UMKM dibanding usaha besar adalah...",
             "o": ["Modal sangat besar", "Lincah dan dekat dengan pelanggan", "Birokrasi yang panjang"], "a": 1},
        ],
        "tugas": [
            {"q": "UMKM diatur secara khusus dalam...",
             "o": ["UU No. 20 Tahun 2008", "UU No. 13 Tahun 2003", "UU No. 8 Tahun 1999"], "a": 0},
            {"q": "Kriteria UMKM diperbarui melalui...",
             "o": ["PP No. 23 Tahun 2018", "PP No. 7 Tahun 2021", "Perpres No. 16 Tahun 2018"], "a": 1},
            {"q": "Berdasarkan omzet, Usaha Mikro berpenjualan tahunan sampai dengan...",
             "o": ["Rp15 miliar", "Rp50 miliar", "Rp2 miliar"], "a": 2},
            {"q": "Berdasarkan modal, Usaha Menengah memiliki modal lebih dari...",
             "o": ["Rp5 miliar sampai Rp10 miliar", "Rp1 miliar sampai Rp5 miliar", "Rp10 miliar sampai Rp50 miliar"], "a": 0},
            {"q": "Modal usaha pada kriteria UMKM dihitung...",
             "o": ["Termasuk tanah dan bangunan tempat usaha", "Di luar tanah dan bangunan tempat usaha", "Hanya dari pinjaman bank"], "a": 1},
            {"q": "Usaha yang melewati batas menengah digolongkan sebagai...",
             "o": ["Usaha Mikro", "Koperasi", "Usaha Besar"], "a": 2},
            {"q": "Usaha 'survival' menurut tipologi UMKM bermakna...",
             "o": ["Usaha sekadar menyambung hidup", "Usaha berskala ekspor", "Perusahaan multinasional"], "a": 0},
            {"q": "Usaha Bu Sari dengan modal Rp90 juta dan omzet Rp480 juta tergolong...",
             "o": ["Usaha Menengah", "Usaha Mikro", "Usaha Besar"], "a": 1},
            {"q": "Status klasifikasi UMKM penting karena menentukan...",
             "o": ["Warna seragam karyawan", "Jenis bantuan, pajak, dan pembiayaan", "Jam buka toko"], "a": 1},
            {"q": "Ciri umum manajemen UMKM adalah...",
             "o": ["Banyak divisi dan prosedur panjang", "Sering sederhana dan dikelola sendiri", "Selalu memakai konsultan asing"], "a": 1},
            {"q": "Berdasarkan omzet, Usaha Menengah berkisar...",
             "o": ["Lebih dari Rp15 miliar sampai Rp50 miliar", "Sampai Rp2 miliar", "Lebih dari Rp50 miliar"], "a": 0},
            {"q": "Pernyataan yang benar tentang UMKM adalah...",
             "o": ["UMKM hanya usaha dagang", "UMKM mencakup usaha produktif berbagai sektor", "UMKM dilarang berbadan usaha"], "a": 1},
        ],
    },
    # ===================================================================== P2
    {
        "id": 2, "cpmk": 1, "prof": "tabligh",
        "judul": "Peran & Kontribusi UMKM",
        "sub": "Sub-CPMK 2 · Mampu menjelaskan peran dan kontribusi UMKM terhadap perekonomian nasional",
        "ayat": "QS As-Saff: 4",
        "ayat_text": "Allah menyukai orang yang berjuang di jalan-Nya dalam barisan yang teratur dan kokoh. UMKM yang terorganisir menjadi kekuatan ekonomi bangsa.",
        "sim": "freeform",
        "baca": """
### Pengantar

Kalau UMKM hanya "usaha kecil", kenapa pemerintah, bank, dan kampus begitu peduli?
Jawabannya: secara nasional UMKM bukan pemain pinggiran, melainkan tulang punggung ekonomi.

### Kontribusi terhadap PDB

UMKM menyumbang sekitar **60 persen Produk Domestik Bruto (PDB)** Indonesia. Artinya,
lebih dari separuh nilai barang dan jasa yang dihasilkan negara ini berasal dari usaha
kecil dan menengah. Angka ini menjadikan UMKM sebagai penggerak utama, bukan pelengkap.

### Penyerapan tenaga kerja

UMKM menyerap sekitar **97 persen tenaga kerja** nasional. Inilah alasan UMKM disebut
**bantalan sosial**: ketika krisis melanda dan perusahaan besar memangkas karyawan, UMKM
justru paling banyak menampung angkatan kerja. Pada krisis 1998 dan pandemi 2020, UMKM
terbukti menjadi penyangga lapangan kerja.

### Pemerataan dan ekonomi kerakyatan

UMKM tersebar sampai ke desa dan pelosok, sehingga kegiatan ekonomi tidak menumpuk di
kota besar saja. Inilah wujud **ekonomi kerakyatan**: pertumbuhan yang melibatkan banyak
orang, bukan segelintir pemodal besar.

### Peran dalam ekspor non-migas

Kontribusi UMKM pada ekspor masih bisa ditingkatkan, tetapi arahnya jelas membaik.
Produk seperti **kopi, kerajinan, fesyen, dan makanan olahan** mulai menembus pasar luar
negeri lewat agregator dan platform digital.

### Posisi di Asia Tenggara

Di hampir seluruh negara ASEAN, UMKM mendominasi jumlah unit usaha. Yang membedakan
tingkat kemajuan antarnegara adalah seberapa baik UMKM didukung **teknologi, pembiayaan,
dan akses pasar**. Negara yang serius membina UMKM-nya tumbuh lebih kuat dan merata.

### Mini-kasus

Sentra keripik di Bandar Lampung menampung puluhan pekerja rumahan, menyerap pisang dari
petani lokal, dan menghidupi toko oleh-oleh. Satu klaster UMKM menggerakkan rantai
ekonomi: petani, pengolah, pengemas, penjual, sampai jasa pengiriman.

### Tips praktis

- Saat menilai UMKM, jangan hanya lihat labanya, lihat juga berapa orang yang ia hidupi.
- Dampak terbesar UMKM sering ada pada rantai pasok lokalnya.

> Nilai profetik (Tabligh): memahami peran UMKM membuat kita mampu meyakinkan orang lain
> bahwa membangun UMKM berarti membangun bangsa.
""",
        "kuis": [
            {"q": "UMKM menyumbang sekitar berapa persen terhadap PDB Indonesia?",
             "o": ["Sekitar 10 persen", "Sekitar 60 persen", "Sekitar 95 persen"], "a": 1},
            {"q": "UMKM disebut bantalan sosial terutama karena...",
             "o": ["Menyerap sangat banyak tenaga kerja", "Membayar pajak paling besar", "Memiliki gedung megah"], "a": 0},
            {"q": "Salah satu produk UMKM yang menembus pasar ekspor adalah...",
             "o": ["Reaktor nuklir", "Kopi dan kerajinan", "Pesawat terbang"], "a": 1},
        ],
        "tugas": [
            {"q": "Kontribusi UMKM terhadap PDB nasional sekitar...",
             "o": ["60 persen", "20 persen", "5 persen"], "a": 0},
            {"q": "UMKM menyerap tenaga kerja nasional sekitar...",
             "o": ["40 persen", "97 persen", "15 persen"], "a": 1},
            {"q": "Istilah 'bantalan sosial' bagi UMKM merujuk pada...",
             "o": ["Gedung mewah", "Pajak besar", "Kemampuan menampung lapangan kerja saat krisis"], "a": 2},
            {"q": "Ekonomi kerakyatan yang didorong UMKM bermakna...",
             "o": ["Ekonomi terpusat di kota besar", "Pertumbuhan yang melibatkan banyak orang", "Hanya menguntungkan pemodal besar"], "a": 1},
            {"q": "Pada krisis 1998 dan pandemi 2020, UMKM terbukti...",
             "o": ["Langsung tutup semua", "Menjadi penyangga lapangan kerja", "Tidak terdampak sama sekali"], "a": 1},
            {"q": "Produk UMKM yang mulai menembus ekspor antara lain...",
             "o": ["Kopi, kerajinan, fesyen, makanan olahan", "Pesawat dan kapal", "Senjata berat"], "a": 0},
            {"q": "Di kawasan ASEAN, dari sisi jumlah unit usaha UMKM umumnya...",
             "o": ["Sangat sedikit", "Mendominasi", "Dilarang"], "a": 1},
            {"q": "Pembeda kemajuan UMKM antarnegara terutama pada...",
             "o": ["Dukungan teknologi, pembiayaan, dan akses pasar", "Warna bendera", "Jumlah hari libur"], "a": 0},
            {"q": "Satu klaster UMKM keripik menggerakkan rantai ekonomi berupa...",
             "o": ["Hanya pemilik usaha", "Petani, pengolah, pengemas, penjual, pengirim", "Hanya bank"], "a": 1},
            {"q": "Saat menilai dampak UMKM, selain laba sebaiknya melihat...",
             "o": ["Warna kemasan", "Jumlah orang yang dihidupi dan rantai pasoknya", "Merek mobil pemilik"], "a": 1},
            {"q": "Pernyataan paling tepat tentang peran UMKM adalah...",
             "o": ["Pelengkap ekonomi yang tidak penting", "Penggerak utama ekonomi nasional", "Hanya ada di kota besar"], "a": 1},
            {"q": "UMKM mendukung pemerataan karena...",
             "o": ["Hanya buka di ibu kota", "Tersebar sampai desa dan pelosok", "Menolak pelanggan desa"], "a": 1},
        ],
    },
    # ===================================================================== P3
    {
        "id": 3, "cpmk": 1, "prof": "fathonah",
        "judul": "Karakteristik & Permasalahan UMKM",
        "sub": "Sub-CPMK 3 · Mampu menerapkan pemahaman tentang karakteristik dan permasalahan UMKM",
        "ayat": "QS Ar-Ra'd: 11",
        "ayat_text": "Sesungguhnya Allah tidak mengubah keadaan suatu kaum sampai mereka mengubah keadaan diri mereka sendiri. Perbaikan UMKM dimulai dari niat dan usaha pelakunya.",
        "sim": "freeform",
        "baca": """
### Pengantar

Memahami karakteristik UMKM membantu kita tahu di mana letak kekuatannya dan di mana
titik rapuhnya. Dari situ, solusi bisa dirancang tepat sasaran.

### Karakteristik khas UMKM

- **Modal terbatas** dan sering bercampur dengan keuangan pribadi pemilik.
- **Manajemen sederhana**, banyak keputusan ada di tangan satu orang (pemilik).
- **Fleksibel dan cepat beradaptasi** terhadap perubahan pasar.
- **Tenaga kerja terbatas**, kerap melibatkan keluarga.
- **Pencatatan administrasi minim**, sehingga sulit memantau kesehatan usaha.

### Lima masalah klasik UMKM

1. **Akses pembiayaan terbatas.** Banyak UMKM belum bankable karena tidak punya
   pencatatan dan agunan yang memadai.
2. **Literasi keuangan rendah.** Uang usaha dan pribadi bercampur, sehingga laba semu
   sering dikira untung besar.
3. **Pemasaran dan akses pasar sempit.** Mengandalkan pelanggan sekitar saja.
4. **Kualitas SDM dan teknologi terbatas.** Belum terbiasa dengan digitalisasi.
5. **Legalitas dan perizinan belum lengkap.** Menghambat masuk ke pasar formal dan ekspor.

### Akar masalah vs gejala

Sering kita melihat **gejala** (penjualan turun) padahal **akar masalahnya** lain
(produk tidak konsisten, harga salah hitung, atau promosi tidak tepat sasaran). Analis
yang baik menelusuri sampai ke akar, bukan berhenti di gejala.

### Mini-kasus

Sebuah katering rumahan mengeluh "tidak pernah punya uang" meski ramai pesanan. Setelah
ditelusuri, ternyata uang usaha dipakai untuk kebutuhan rumah tangga. Masalahnya bukan
penjualan, melainkan **tidak ada pemisahan keuangan**. Solusinya sederhana: buka rekening
usaha terpisah dan catat kas harian.

### Tips praktis

- Pisahkan keuangan usaha dan pribadi sejak hari pertama.
- Catat transaksi harian, sekecil apa pun.
- Saat ada masalah, tanyakan "kenapa" beberapa kali untuk menemukan akarnya.

> Nilai profetik (Fathonah): kecerdasan sejati adalah menemukan akar masalah, lalu
> memperbaikinya dari dalam diri dan usaha sendiri.
""",
        "kuis": [
            {"q": "Hambatan klasik UMKM yang paling sering muncul adalah...",
             "o": ["Akses pembiayaan terbatas", "Kelebihan modal", "Terlalu banyak tenaga ahli"], "a": 0},
            {"q": "Masalah pencatatan keuangan UMKM umumnya disebabkan...",
             "o": ["Mencampur uang usaha dan pribadi", "Terlalu banyak akuntan", "Sistem ERP mahal"], "a": 0},
            {"q": "Analis yang baik menelusuri masalah sampai ke...",
             "o": ["Gejala permukaan", "Akar penyebab", "Tebakan"], "a": 1},
        ],
        "tugas": [
            {"q": "Karakteristik khas UMKM antara lain...",
             "o": ["Modal terbatas dan manajemen sederhana", "Modal tak terbatas", "Selalu berskala global"], "a": 0},
            {"q": "Istilah 'bankable' berkaitan dengan...",
             "o": ["Kelayakan memperoleh kredit bank", "Jumlah follower", "Warna kemasan"], "a": 0},
            {"q": "Penyebab utama UMKM sulit dibiayai bank adalah...",
             "o": ["Bunga terlalu rendah", "Tidak ada pencatatan dan agunan memadai", "Terlalu banyak laporan"], "a": 1},
            {"q": "Akibat uang usaha dan pribadi bercampur adalah...",
             "o": ["Laba semu dikira untung besar", "Pajak otomatis nol", "Modal bertambah sendiri"], "a": 0},
            {"q": "Literasi keuangan yang rendah pada UMKM berarti...",
             "o": ["Sangat mahir membuat laporan", "Kurang paham mengelola dan mencatat keuangan", "Punya banyak akuntan"], "a": 1},
            {"q": "Masalah legalitas UMKM dapat menghambat...",
             "o": ["Masuk pasar formal dan ekspor", "Tidur malam", "Pembelian bahan baku gratis"], "a": 0},
            {"q": "Perbedaan gejala dan akar masalah penting karena...",
             "o": ["Solusi harus menyasar akar, bukan gejala", "Gejala selalu salah", "Akar tidak perlu dicari"], "a": 0},
            {"q": "Pada kasus katering yang 'tak pernah punya uang', akar masalahnya...",
             "o": ["Penjualan sepi", "Tidak ada pemisahan keuangan usaha-pribadi", "Karyawan terlalu banyak"], "a": 1},
            {"q": "Langkah pertama memperbaiki keuangan UMKM adalah...",
             "o": ["Menutup usaha", "Memisahkan rekening usaha dan mencatat kas", "Menaikkan harga 10 kali lipat"], "a": 1},
            {"q": "Fleksibilitas UMKM merupakan...",
             "o": ["Kelemahan utama", "Kekuatan untuk cepat beradaptasi", "Hal yang dilarang"], "a": 1},
            {"q": "Keterbatasan SDM dan teknologi membuat UMKM...",
             "o": ["Lebih lambat berdigitalisasi", "Otomatis go global", "Bebas pajak"], "a": 0},
            {"q": "Teknik 'bertanya kenapa beberapa kali' berguna untuk...",
             "o": ["Menemukan akar masalah", "Menambah gejala", "Menghindari solusi"], "a": 0},
        ],
    },
    # ===================================================================== P4
    {
        "id": 4, "cpmk": 2, "prof": "amanah",
        "judul": "Regulasi, Kebijakan & Ekosistem UMKM",
        "sub": "Sub-CPMK 4 · Mampu menjelaskan regulasi, kebijakan pemerintah, dan ekosistem pendukung UMKM",
        "ayat": "QS An-Nisa: 58",
        "ayat_text": "Sesungguhnya Allah menyuruhmu menyampaikan amanat kepada yang berhak dan menetapkan hukum dengan adil. Mengurus legalitas usaha adalah bentuk amanah dan ketaatan.",
        "sim": "freeform",
        "baca": """
### Pengantar

Usaha yang ingin tumbuh besar harus naik kelas dari informal ke formal. Kuncinya adalah
memahami regulasi, memanfaatkan kebijakan, dan menggandeng ekosistem pendukung.

### Legalitas dasar yang wajib dipahami

- **NIB (Nomor Induk Berusaha)**: identitas usaha yang diterbitkan lewat sistem **OSS
  (Online Single Submission)**. Gratis dan jadi pintu masuk perizinan lain.
- **NPWP**: untuk urusan perpajakan usaha.
- **PIRT / izin edar**: untuk produk pangan olahan rumahan; **BPOM** untuk skala lebih besar.
- **Sertifikat Halal**: makin penting agar produk diterima pasar luas, kini diurus lewat
  **BPJPH**.
- **Merek (HKI)**: melindungi nama dan logo usaha dari peniruan.

### Kebijakan dan dukungan pemerintah

- **KUR (Kredit Usaha Rakyat)**: pembiayaan bersubsidi bunga untuk usaha produktif dan layak.
- **Pajak final UMKM** yang ringan (tarif khusus berdasarkan PP terkait) untuk omzet tertentu.
- **Program pendampingan** dari Kementerian Koperasi dan UKM, Dinas Koperasi daerah,
  serta inkubator kampus.

### Ekosistem pendukung

UMKM tidak berjalan sendiri. Ada banyak pihak yang membentuk ekosistemnya:
- **Lembaga keuangan**: bank, BPR, koperasi simpan pinjam, fintech yang diawasi **OJK**.
- **Pemerintah dan BUMN**: pelatihan, bantuan alat, dan program kemitraan.
- **Marketplace dan platform digital**: membuka akses pasar nasional.
- **Perguruan tinggi**: riset, pendampingan, dan inkubasi bisnis.

### Mengapa peran OJK penting

OJK mengawasi sektor jasa keuangan agar UMKM tidak terjebak pinjaman ilegal (pinjol
ilegal) yang merugikan. Memilih lembaga keuangan berizin OJK adalah bagian dari sikap
hati-hati dan amanah.

### Mini-kasus

Konveksi "Mitra Jaya" sulit ikut tender seragam sekolah karena belum punya NIB. Setelah
mengurus NIB lewat OSS dan melengkapi NPWP, ia bisa mengikuti pengadaan resmi dan
omzetnya naik. Legalitas membuka pintu yang sebelumnya tertutup.

### Tips praktis

- Urus NIB lebih dulu karena gratis dan menjadi syarat banyak hal.
- Pilih pembiayaan dari lembaga yang terdaftar di OJK.
- Lengkapi sertifikat sesuai jenis produk (PIRT/BPOM/Halal).

> Nilai profetik (Amanah): mematuhi aturan dan mengurus legalitas adalah wujud
> tanggung jawab terhadap pelanggan, negara, dan usaha itu sendiri.
""",
        "kuis": [
            {"q": "Sistem perizinan usaha online di Indonesia disebut...",
             "o": ["OSS", "ATM", "SPP"], "a": 0},
            {"q": "Lembaga yang mengawasi sektor jasa keuangan adalah...",
             "o": ["OJK", "BMKG", "KPU"], "a": 0},
            {"q": "KUR ditujukan untuk...",
             "o": ["Usaha produktif dan layak", "Membeli barang mewah", "Liburan"], "a": 0},
        ],
        "tugas": [
            {"q": "Identitas usaha yang diterbitkan lewat OSS adalah...",
             "o": ["NIB", "SIM", "STNK"], "a": 0},
            {"q": "OSS adalah singkatan dari...",
             "o": ["Online Single Submission", "Open Source Software", "Office Supply System"], "a": 0},
            {"q": "Sertifikat untuk pangan olahan rumahan UMKM adalah...",
             "o": ["PIRT", "SIM", "Paspor"], "a": 0},
            {"q": "Sertifikat Halal kini diurus melalui...",
             "o": ["BPJPH", "KPU", "BMKG"], "a": 0},
            {"q": "Perlindungan nama dan logo usaha diperoleh lewat...",
             "o": ["Pendaftaran Merek (HKI)", "Pembelian domain saja", "Stiker biasa"], "a": 0},
            {"q": "KUR (Kredit Usaha Rakyat) bercirikan...",
             "o": ["Pembiayaan bersubsidi bunga untuk usaha produktif", "Hadiah tanpa kewajiban", "Pinjaman untuk barang mewah"], "a": 0},
            {"q": "Lembaga yang mengawasi jasa keuangan termasuk fintech adalah...",
             "o": ["OJK", "Kemenhub", "PSSI"], "a": 0},
            {"q": "Memilih pinjaman dari lembaga berizin OJK bertujuan...",
             "o": ["Menghindari pinjol ilegal yang merugikan", "Menambah bunga", "Menghindari pelanggan"], "a": 0},
            {"q": "Pada kasus konveksi 'Mitra Jaya', yang membuka peluang tender adalah...",
             "o": ["Mengganti warna logo", "Kepemilikan NIB dan NPWP", "Menutup toko"], "a": 1},
            {"q": "Perizinan yang sebaiknya diurus paling awal karena gratis adalah...",
             "o": ["NIB lewat OSS", "Sertifikat tanah", "Izin mendirikan pabrik baja"], "a": 0},
            {"q": "Pihak yang termasuk ekosistem pendukung UMKM adalah...",
             "o": ["Bank, pemerintah, marketplace, kampus", "Hanya pemilik usaha", "Hanya pesaing"], "a": 0},
            {"q": "Untuk urusan perpajakan usaha diperlukan...",
             "o": ["NPWP", "KTP pelajar", "Kartu perpustakaan"], "a": 0},
        ],
    },
    # ===================================================================== P5
    {
        "id": 5, "cpmk": 2, "prof": "fathonah",
        "judul": "Model Bisnis & Kewirausahaan",
        "sub": "Sub-CPMK 5 · Mampu menjelaskan model bisnis dan kewirausahaan dalam UMKM",
        "ayat": "QS Al-Hasyr: 18",
        "ayat_text": "Hai orang-orang beriman, bertakwalah kepada Allah dan hendaklah setiap diri memperhatikan apa yang telah diperbuatnya untuk hari esok. Merancang model bisnis adalah bentuk merencanakan hari esok.",
        "sim": "bmc",
        "baca": """
### Pengantar

Banyak UMKM memulai usaha tanpa rencana yang jelas, lalu kebingungan saat menghadapi
masalah. Model bisnis membantu kita melihat keseluruhan usaha dalam satu gambar utuh
sebelum benar-benar mengeluarkan modal besar.

### Apa itu model bisnis?

Model bisnis adalah **cara sebuah usaha menciptakan, memberikan, dan menangkap nilai**.
Sederhananya: dari mana uang masuk, untuk siapa, dengan cara apa, dan berapa biayanya.

### Business Model Canvas (BMC)

Alat satu halaman paling populer untuk merancang model bisnis. Terdiri dari **9 blok**:
1. **Segmen Pelanggan**: siapa yang dilayani.
2. **Proposisi Nilai**: masalah apa yang dipecahkan dan nilai lebihnya.
3. **Saluran**: bagaimana produk sampai ke pelanggan.
4. **Hubungan Pelanggan**: cara menjaga dan merawat pelanggan.
5. **Arus Pendapatan**: dari mana uang masuk.
6. **Sumber Daya Utama**: aset, SDM, dan alat penting.
7. **Aktivitas Utama**: kegiatan inti usaha.
8. **Mitra Utama**: pemasok dan rekan strategis.
9. **Struktur Biaya**: biaya terbesar usaha.

### Semangat kewirausahaan

Wirausaha sejati bukan sekadar berdagang, tetapi punya mental: berani mengambil risiko
terukur, kreatif mencari peluang, tekun, dan jujur. Dalam Islam, teladan terbaik adalah
Rasulullah yang dikenal jujur (Shiddiq) dan dapat dipercaya (Amanah) dalam berdagang.

### MVP: menguji ide dengan modal kecil

**MVP (Minimum Viable Product)** adalah versi paling sederhana dari produk yang sudah
bisa diuji ke pelanggan. Daripada langsung buka 5 cabang, lebih bijak membuat produk
terbatas dulu, mengumpulkan umpan balik, lalu memperbaiki. Ini menghemat modal dan
menurunkan risiko gagal.

### Mini-kasus

Seorang mahasiswa ingin jualan kopi susu. Daripada langsung menyewa kios, ia memulai
dengan jualan pre-order ke teman sekelas (MVP). Setelah tahu rasa mana yang paling laku
dan berapa permintaannya, baru ia menambah modal. Risikonya kecil, belajarnya cepat.

### Tips praktis

- Isi BMC sebelum mengeluarkan modal besar.
- Uji ide dengan MVP, jangan langsung skala besar.
- Fokus pada proposisi nilai: kenapa orang harus beli darimu, bukan dari yang lain.

> Nilai profetik (Fathonah): merancang model bisnis dan menguji lewat MVP adalah wujud
> kecerdasan merencanakan hari esok dengan risiko terukur.
""",
        "kuis": [
            {"q": "Alat satu halaman untuk merancang model bisnis disebut...",
             "o": ["Business Model Canvas", "Neraca saldo", "Struk belanja"], "a": 0},
            {"q": "MVP berfungsi untuk...",
             "o": ["Menguji ide dengan modal kecil", "Membuka 10 cabang sekaligus", "Menghindari pelanggan"], "a": 0},
            {"q": "Proposisi nilai menjawab pertanyaan...",
             "o": ["Kenapa orang harus membeli darimu", "Berapa gaji pemilik", "Di mana kantor pajak"], "a": 0},
        ],
        "tugas": [
            {"q": "Model bisnis pada intinya menjelaskan cara usaha...",
             "o": ["Menciptakan, memberikan, dan menangkap nilai", "Menghindari pelanggan", "Menyembunyikan produk"], "a": 0},
            {"q": "Jumlah blok dalam Business Model Canvas adalah...",
             "o": ["9 blok", "3 blok", "20 blok"], "a": 0},
            {"q": "Blok yang menjelaskan masalah yang dipecahkan produk adalah...",
             "o": ["Proposisi Nilai", "Struktur Biaya", "Mitra Utama"], "a": 0},
            {"q": "MVP adalah singkatan dari...",
             "o": ["Minimum Viable Product", "Most Valuable Player", "Maximum Volume Price"], "a": 0},
            {"q": "Manfaat utama MVP adalah...",
             "o": ["Menguji ide dengan risiko dan modal kecil", "Langsung untung besar", "Menghindari umpan balik"], "a": 0},
            {"q": "Pada kasus mahasiswa kopi susu, bentuk MVP-nya adalah...",
             "o": ["Pre-order ke teman sekelas", "Langsung sewa 5 kios", "Membeli pabrik"], "a": 0},
            {"q": "Blok 'Arus Pendapatan' menjelaskan...",
             "o": ["Dari mana uang masuk", "Warna logo", "Nama pesaing"], "a": 0},
            {"q": "Karakter wirausaha sejati antara lain...",
             "o": ["Berani ambil risiko terukur, kreatif, tekun, jujur", "Boros dan ceroboh", "Menipu pelanggan"], "a": 0},
            {"q": "Teladan kejujuran berdagang dalam Islam adalah...",
             "o": ["Sifat Shiddiq dan Amanah Rasulullah", "Sifat boros", "Menyembunyikan cacat barang"], "a": 0},
            {"q": "Blok 'Segmen Pelanggan' menjawab...",
             "o": ["Siapa yang dilayani usaha", "Berapa pajak", "Kapan libur"], "a": 0},
            {"q": "Mengisi BMC sebaiknya dilakukan...",
             "o": ["Sebelum mengeluarkan modal besar", "Setelah bangkrut", "Tidak perlu sama sekali"], "a": 0},
            {"q": "Blok 'Mitra Utama' berisi...",
             "o": ["Pemasok dan rekan strategis", "Daftar pelanggan yang kabur", "Nilai pajak"], "a": 0},
        ],
    },
    # ===================================================================== P6
    {
        "id": 6, "cpmk": 3, "prof": "amanah",
        "judul": "Manajemen Keuangan Sederhana",
        "sub": "Sub-CPMK 6 · Mampu menjelaskan manajemen keuangan sederhana untuk UMKM",
        "ayat": "QS Al-Baqarah: 282",
        "ayat_text": "Hai orang-orang beriman, apabila kamu bermuamalah tidak secara tunai untuk waktu yang ditentukan, hendaklah kamu menuliskannya. Mencatat keuangan adalah perintah yang menjaga keadilan.",
        "sim": "labarugi",
        "baca": """
### Pengantar

Banyak UMKM ramai pembeli tetapi tetap "tekor". Penyebabnya hampir selalu sama:
keuangan tidak dikelola dengan benar. Bab ini mengajarkan dasar keuangan yang sederhana
tetapi mengubah nasib usaha.

### Aturan emas: pisahkan uang usaha dan pribadi

Ini fondasi paling penting. Buka rekening usaha terpisah. Gaji pemilik dianggap sebagai
biaya, bukan mengambil uang kas seenaknya. Dengan begitu, kita tahu apakah usahanya yang
untung atau hanya kantong pribadi yang dipakai.

### Tiga laporan dasar

1. **Catatan kas (cash flow)**: uang masuk dan keluar harian. Menjaga agar usaha selalu
   punya uang untuk operasional.
2. **Laporan laba rugi**: menunjukkan untung atau rugi dalam satu periode.
3. **Neraca sederhana**: daftar harta, utang, dan modal.

### Rumus inti

- **Laba = Pendapatan - Total Biaya**
- **Margin laba = (Laba / Pendapatan) x 100 persen**

Margin memberi tahu seberapa efisien usaha. UMKM sehat umumnya menjaga margin di atas
sekitar 15 persen, tergantung jenis usaha.

### Beda untung dan uang kas

Untung di atas kertas tidak otomatis berarti ada uang di tangan, terutama bila banyak
penjualan dilakukan dengan utang (piutang). Inilah kenapa **arus kas** harus dipantau
terpisah dari laba.

### Mini-kasus

Warung "Dapur Bunda" mencatat pendapatan Rp22 juta sebulan dengan total biaya Rp17,3
juta, sehingga laba Rp4,7 juta dan margin sekitar 21 persen. Setelah memisahkan uang
pribadi, pemilik baru sadar usahanya sebenarnya sehat; masalah sebelumnya hanya karena
kas usaha dipakai belanja rumah.

### Tips praktis

- Catat setiap transaksi, sekecil apa pun, setiap hari.
- Tetapkan gaji tetap untuk pemilik agar kas usaha tidak bocor.
- Pantau arus kas, jangan hanya melihat laba.

> Nilai profetik (Amanah): mencatat dan mengelola keuangan dengan jujur adalah amanah
> yang menjaga keadilan bagi usaha, keluarga, dan mitra.
""",
        "kuis": [
            {"q": "Aturan emas keuangan UMKM adalah...",
             "o": ["Memisahkan uang usaha dan pribadi", "Mencampur semua uang", "Tidak mencatat"], "a": 0},
            {"q": "Rumus laba yang benar adalah...",
             "o": ["Pendapatan dikurangi total biaya", "Pendapatan ditambah biaya", "Biaya dikurangi modal"], "a": 0},
            {"q": "Arus kas perlu dipantau terpisah dari laba karena...",
             "o": ["Untung di kertas belum tentu ada uangnya", "Laba selalu salah", "Kas tidak penting"], "a": 0},
        ],
        "tugas": [
            {"q": "Fondasi paling penting keuangan UMKM adalah...",
             "o": ["Memisahkan uang usaha dan pribadi", "Mencampur semua uang", "Tidak menggaji pemilik dari biaya"], "a": 0},
            {"q": "Laporan yang menunjukkan untung atau rugi adalah...",
             "o": ["Laporan laba rugi", "Kartu nama", "Surat izin"], "a": 0},
            {"q": "Rumus laba yang tepat adalah...",
             "o": ["Pendapatan - Total Biaya", "Pendapatan + Biaya", "Biaya - Modal"], "a": 0},
            {"q": "Margin laba dihitung dengan...",
             "o": ["(Laba / Pendapatan) x 100 persen", "Pendapatan x stok", "Modal + utang"], "a": 0},
            {"q": "Catatan kas (cash flow) mencatat...",
             "o": ["Uang masuk dan keluar", "Warna kemasan", "Nama pesaing"], "a": 0},
            {"q": "Gaji pemilik sebaiknya diperlakukan sebagai...",
             "o": ["Biaya usaha", "Pengambilan kas seenaknya", "Laba bersih"], "a": 0},
            {"q": "Untung di atas kertas belum tentu ada uangnya bila...",
             "o": ["Banyak penjualan dilakukan secara utang/piutang", "Semua tunai", "Tidak ada penjualan"], "a": 0},
            {"q": "Pada kasus 'Dapur Bunda', laba Rp4,7 juta dari pendapatan Rp22 juta memberi margin sekitar...",
             "o": ["21 persen", "60 persen", "5 persen"], "a": 0},
            {"q": "Neraca sederhana memuat...",
             "o": ["Harta, utang, dan modal", "Daftar lagu", "Jadwal libur"], "a": 0},
            {"q": "UMKM sehat umumnya menjaga margin laba...",
             "o": ["Di atas sekitar 15 persen", "Selalu negatif", "Tepat 0 persen"], "a": 0},
            {"q": "Manfaat menetapkan gaji tetap pemilik adalah...",
             "o": ["Mencegah kas usaha bocor", "Menaikkan pajak", "Mengurangi pelanggan"], "a": 0},
            {"q": "Kebiasaan keuangan yang dianjurkan adalah...",
             "o": ["Mencatat transaksi harian", "Tidak mencatat", "Mencampur rekening"], "a": 0},
        ],
    },
    # ===================================================================== P7
    {
        "id": 7, "cpmk": 3, "prof": "fathonah",
        "judul": "Perencanaan Keuangan & Akses Pembiayaan",
        "sub": "Sub-CPMK 7 · Mampu menerapkan perencanaan keuangan dan akses pembiayaan UMKM",
        "ayat": "QS Yusuf: 47-48",
        "ayat_text": "Nabi Yusuf mengajarkan menabung hasil panen untuk menghadapi masa sulit. Perencanaan keuangan dan cadangan adalah hikmah yang diajarkan sejak dahulu.",
        "sim": "bep",
        "baca": """
### Pengantar

Setelah bisa mencatat keuangan, langkah berikutnya adalah merencanakan: berapa modal yang
dibutuhkan, kapan balik modal, dan dari mana sumber dananya. Ini bekal sebelum mengajukan
pembiayaan.

### Break Even Point (BEP)

BEP adalah titik **tidak untung dan tidak rugi**: total pendapatan sama dengan total
biaya. Sangat penting untuk tahu berapa banyak yang harus dijual agar usaha mulai untung.

- **Margin kontribusi per unit = Harga jual - Biaya variabel per unit**
- **BEP (unit) = Biaya tetap / Margin kontribusi per unit**
- **BEP (rupiah) = BEP unit x Harga jual**

### Biaya tetap vs biaya variabel

- **Biaya tetap**: tidak berubah meski produksi naik-turun (sewa, gaji tetap).
- **Biaya variabel**: berubah mengikuti jumlah produksi (bahan baku, kemasan).

### Sumber pembiayaan UMKM

1. **Modal sendiri** dan tabungan: paling aman, tanpa bunga.
2. **KUR (Kredit Usaha Rakyat)**: pinjaman bersubsidi untuk usaha produktif dan layak.
3. **Bank dan BPR**: kredit modal kerja atau investasi.
4. **Koperasi** dan lembaga keuangan mikro.
5. **Fintech lending berizin OJK**: cepat, tetapi cermati bunganya.
6. **Hibah dan program pemerintah**: bila tersedia.

Hindari **pinjol ilegal** yang berbunga mencekik dan menagih dengan cara melanggar hukum.

### Menyusun proyeksi sederhana

Sebelum berutang, buat proyeksi: perkiraan penjualan, biaya, dan kapan BEP tercapai.
Pemberi pinjaman menyukai UMKM yang punya rencana jelas, bukan sekadar optimisme.

### Mini-kasus

Keripik Bu Sari menjual seharga Rp18.000 dengan biaya variabel Rp10.500 per bungkus dan
biaya tetap Rp5,5 juta per bulan. Margin kontribusi Rp7.500, sehingga BEP sekitar 734
bungkus per bulan. Setelah melewati angka itu, barulah ia untung. Data ini juga
memperkuat pengajuan KUR-nya.

### Tips praktis

- Hitung BEP sebelum menetapkan target penjualan.
- Pilih pembiayaan termurah dan paling aman lebih dulu (modal sendiri, lalu KUR).
- Bawa catatan keuangan rapi saat mengajukan pinjaman.

> Nilai profetik (Fathonah): merencanakan keuangan dan menyiapkan cadangan adalah hikmah
> yang membuat usaha bertahan di masa sulit.
""",
        "kuis": [
            {"q": "BEP dalam unit dihitung dengan rumus...",
             "o": ["Biaya tetap dibagi margin kontribusi per unit", "Harga jual dikali unit", "Modal ditambah utang"], "a": 0},
            {"q": "KUR ditujukan untuk...",
             "o": ["Usaha produktif dan layak", "Membeli barang mewah", "Liburan keluarga"], "a": 0},
            {"q": "Pada titik BEP, kondisi usaha adalah...",
             "o": ["Tidak untung dan tidak rugi", "Untung besar", "Pasti bangkrut"], "a": 0},
        ],
        "tugas": [
            {"q": "BEP (Break Even Point) adalah titik...",
             "o": ["Tidak untung dan tidak rugi", "Laba maksimal", "Pasti rugi"], "a": 0},
            {"q": "Margin kontribusi per unit dihitung dari...",
             "o": ["Harga jual - biaya variabel per unit", "Biaya tetap x unit", "Modal - pajak"], "a": 0},
            {"q": "Rumus BEP dalam unit adalah...",
             "o": ["Biaya tetap / margin kontribusi per unit", "Harga jual x unit", "Pendapatan - laba"], "a": 0},
            {"q": "Contoh biaya tetap adalah...",
             "o": ["Sewa tempat dan gaji tetap", "Bahan baku per produk", "Kemasan per unit"], "a": 0},
            {"q": "Contoh biaya variabel adalah...",
             "o": ["Bahan baku dan kemasan", "Sewa gedung", "Gaji tetap bulanan"], "a": 0},
            {"q": "Sumber pembiayaan paling aman dan tanpa bunga adalah...",
             "o": ["Modal sendiri/tabungan", "Pinjol ilegal", "Rentenir"], "a": 0},
            {"q": "Pinjaman bersubsidi untuk usaha produktif dan layak adalah...",
             "o": ["KUR", "Pinjol ilegal", "Arisan"], "a": 0},
            {"q": "Yang harus dihindari karena bunga mencekik dan menagih melanggar hukum...",
             "o": ["Pinjol ilegal", "KUR", "Koperasi resmi"], "a": 0},
            {"q": "Pada kasus Bu Sari (harga Rp18.000, BV Rp10.500), margin kontribusinya...",
             "o": ["Rp7.500", "Rp28.500", "Rp10.500"], "a": 0},
            {"q": "Sebelum berutang, UMKM sebaiknya menyusun...",
             "o": ["Proyeksi penjualan, biaya, dan BEP", "Daftar liburan", "Daftar pesaing pribadi"], "a": 0},
            {"q": "Pemberi pinjaman lebih menyukai UMKM yang...",
             "o": ["Punya rencana dan catatan jelas", "Hanya optimis tanpa data", "Tidak mencatat apa pun"], "a": 0},
            {"q": "BEP dalam rupiah dihitung dari...",
             "o": ["BEP unit x harga jual", "Biaya tetap - laba", "Modal x pajak"], "a": 0},
        ],
    },
    # ===================================================================== P8
    {
        "id": 8, "cpmk": 3, "prof": "tabligh",
        "judul": "Strategi Pemasaran Konvensional",
        "sub": "Sub-CPMK 8 · Mampu menjelaskan strategi pemasaran konvensional untuk UMKM",
        "ayat": "QS Al-Mutaffifin: 1-3",
        "ayat_text": "Celakalah bagi orang yang curang dalam takaran dan timbangan. Pemasaran yang jujur, harga yang adil, dan takaran yang benar adalah perintah agama.",
        "sim": "harga",
        "baca": """
### Pengantar

Produk bagus saja tidak cukup bila tidak ada yang tahu. Pemasaran adalah seni dan ilmu
menghubungkan produk dengan orang yang membutuhkannya, secara jujur dan menguntungkan.

### Bauran pemasaran (Marketing Mix 4P)

1. **Product (Produk)**: kualitas, kemasan, merek, dan manfaat.
2. **Price (Harga)**: nilai yang dibayar pelanggan; harus menutup biaya dan memberi laba.
3. **Place (Tempat/Distribusi)**: bagaimana produk sampai ke pelanggan.
4. **Promotion (Promosi)**: cara mengenalkan produk (spanduk, mulut ke mulut, brosur, event).

### STP: Segmentation, Targeting, Positioning

- **Segmentation**: membagi pasar menjadi kelompok yang lebih spesifik.
- **Targeting**: memilih kelompok yang paling tepat dilayani.
- **Positioning**: menempatkan citra produk di benak pelanggan ("kopi murah enak", dll).

### Strategi penetapan harga

- **Cost-plus pricing**: harga = biaya pokok + markup keuntungan.
- **Harga berbasis nilai**: berdasarkan manfaat yang dirasakan pelanggan.
- **Harga kompetitif**: menyesuaikan dengan pesaing.

Harga harus **jujur dan adil**: menutup biaya, wajar bagi pelanggan, dan tidak menipu
lewat takaran yang dikurangi.

### Branding sederhana untuk UMKM

Merek bukan hanya logo, tetapi janji dan citra. UMKM bisa membangun merek lewat nama yang
mudah diingat, kemasan rapi, kualitas konsisten, dan pelayanan ramah.

### Mini-kasus

Katering "Dapur Bunda" menetapkan harga nasi kotak Rp25.000 dengan HPP Rp16.000 (markup
sekitar 56 persen). Harga pesaing Rp27.000, jadi posisinya kompetitif. Ditambah pelayanan
ramah dan tepat waktu, pelanggan setia bertambah.

### Tips praktis

- Pastikan harga menutup HPP dan memberi laba sehat.
- Kenali siapa target pasarmu sebelum membuat promosi.
- Bangun merek lewat konsistensi kualitas, bukan janji berlebihan.

> Nilai profetik (Tabligh & Shiddiq): menyampaikan keunggulan produk boleh, tetapi harus
> jujur, dengan takaran dan harga yang adil.
""",
        "kuis": [
            {"q": "Empat unsur marketing mix (4P) adalah...",
             "o": ["Product, Price, Place, Promotion", "Plan, Pray, Push, Profit", "People, Power, Phone, Photo"], "a": 0},
            {"q": "Strategi penetapan harga berbasis biaya + markup disebut...",
             "o": ["Cost-plus pricing", "Harga acak", "Harga gratis"], "a": 0},
            {"q": "Positioning bertujuan...",
             "o": ["Menempatkan citra produk di benak pelanggan", "Menyembunyikan produk", "Menaikkan pajak"], "a": 0},
        ],
        "tugas": [
            {"q": "Empat unsur bauran pemasaran (4P) adalah...",
             "o": ["Product, Price, Place, Promotion", "Plan, Pray, Push, Profit", "People, Phone, Photo, Power"], "a": 0},
            {"q": "Unsur 'Place' dalam 4P berkaitan dengan...",
             "o": ["Distribusi agar produk sampai ke pelanggan", "Warna logo", "Pajak"], "a": 0},
            {"q": "Segmentation berarti...",
             "o": ["Membagi pasar menjadi kelompok lebih spesifik", "Menjual ke semua tanpa pilih", "Menutup usaha"], "a": 0},
            {"q": "Targeting adalah...",
             "o": ["Memilih kelompok pasar yang paling tepat dilayani", "Menaikkan harga acak", "Menghapus produk"], "a": 0},
            {"q": "Positioning berhubungan dengan...",
             "o": ["Citra produk di benak pelanggan", "Lokasi gudang", "Jumlah karyawan"], "a": 0},
            {"q": "Cost-plus pricing menetapkan harga dari...",
             "o": ["Biaya pokok + markup keuntungan", "Harga acak", "Harga pesaing dikurangi pajak"], "a": 0},
            {"q": "Harga yang baik bagi UMKM harus...",
             "o": ["Menutup biaya dan memberi laba secara adil", "Selalu termurah meski rugi", "Menipu lewat takaran"], "a": 0},
            {"q": "Pada kasus 'Dapur Bunda' (harga Rp25.000, HPP Rp16.000), markup-nya sekitar...",
             "o": ["56 persen", "5 persen", "200 persen"], "a": 0},
            {"q": "Merek (branding) bagi UMKM pada hakikatnya adalah...",
             "o": ["Janji dan citra, bukan sekadar logo", "Hanya stiker", "Tidak penting"], "a": 0},
            {"q": "Larangan dalam pemasaran menurut nilai profetik adalah...",
             "o": ["Curang dalam takaran dan timbangan", "Memberi pelayanan ramah", "Menjaga kualitas"], "a": 0},
            {"q": "Promosi sederhana untuk UMKM dapat berupa...",
             "o": ["Mulut ke mulut, spanduk, brosur, event", "Menyembunyikan produk", "Menolak pembeli"], "a": 0},
            {"q": "Membangun merek yang kuat dilakukan dengan...",
             "o": ["Konsistensi kualitas dan pelayanan", "Janji berlebihan", "Sering ganti nama"], "a": 0},
        ],
    },
    # ===================================================================== P9
    {
        "id": 9, "cpmk": 3, "prof": "fathonah",
        "judul": "Pemasaran Digital & E-Commerce",
        "sub": "Sub-CPMK 9 · Mampu menerapkan strategi pemasaran digital dan e-commerce untuk UMKM",
        "ayat": "QS An-Nisa: 29",
        "ayat_text": "Janganlah kamu memakan harta sesamamu dengan jalan batil, kecuali dengan perdagangan yang berdasar saling rida. Jual beli daring pun harus jujur dan saling rela.",
        "sim": "iklan",
        "baca": """
### Pengantar

Hari ini pasar terbesar ada di genggaman: media sosial dan marketplace. UMKM yang melek
digital bisa menjangkau pelanggan jauh melampaui wilayahnya, bahkan sampai ekspor.

### Saluran digital utama

- **Media sosial** (Instagram, TikTok, Facebook): membangun merek dan menarik perhatian.
- **Marketplace** (Tokopedia, Shopee, dll): tempat transaksi dengan trafik besar.
- **WhatsApp Business**: melayani pesanan dan menjaga hubungan pelanggan.
- **Google Maps / Bisnisku**: penting bagi UMKM yang punya lokasi fisik.

### Konten yang menjual

Konten efektif itu **relevan, menarik, dan jelas tujuannya**. Formula sederhana: tunjukkan
masalah, tawarkan solusi (produkmu), beri bukti (testimoni/foto), lalu ajak bertindak
(beli sekarang, klik link).

### Memahami angka iklan digital

- **CPC (Cost per Click)**: biaya tiap klik iklan.
- **Konversi**: persentase pengunjung yang menjadi pembeli.
- **AOV (Average Order Value)**: rata-rata nilai belanja per pembeli.
- **ROAS (Return on Ad Spend)** = Pendapatan dari iklan / Biaya iklan. ROAS 2x berarti
  tiap Rp1 iklan menghasilkan Rp2 penjualan. Di bawah 1x berarti rugi.

### Funnel sederhana

Orang biasanya melewati tahap: **melihat (awareness) → tertarik → mempertimbangkan →
membeli → loyal**. Tugas konten dan iklan adalah menggeser orang dari satu tahap ke tahap
berikutnya.

### Mini-kasus

Keripik Bu Sari beriklan Rp1,5 juta dengan CPC Rp900, konversi 4 persen, dan AOV Rp55.000.
Perkiraan: sekitar 1.667 klik, 67 pembeli, pendapatan sekitar Rp3,67 juta, ROAS sekitar
2,4x. Iklannya sehat, layak dilanjutkan sambil terus memperbaiki konten.

### Tips praktis

- Mulai dengan anggaran kecil, ukur ROAS, baru tingkatkan yang terbukti untung.
- Foto produk yang jelas sering kali lebih penting daripada anggaran besar.
- Balas chat pelanggan dengan cepat dan sopan; itu bagian dari penjualan.

> Nilai profetik (Shiddiq): di dunia digital pun, jual beli harus jujur, deskripsi sesuai
> kenyataan, dan dilakukan atas dasar saling rela.
""",
        "kuis": [
            {"q": "ROAS dalam iklan digital mengukur...",
             "o": ["Pendapatan dibanding biaya iklan", "Jumlah follower", "Lama menonton video"], "a": 0},
            {"q": "Konversi (conversion) berarti...",
             "o": ["Pengunjung yang berubah menjadi pembeli", "Jumlah klik saja", "Banyak komentar negatif"], "a": 0},
            {"q": "Keunggulan e-commerce bagi UMKM adalah...",
             "o": ["Menjangkau pasar lebih luas tanpa batas wilayah", "Pasar makin sempit", "Sewa toko makin mahal"], "a": 0},
        ],
        "tugas": [
            {"q": "ROAS adalah singkatan dari...",
             "o": ["Return on Ad Spend", "Rate of Annual Sales", "Return of All Stock"], "a": 0},
            {"q": "ROAS 2x bermakna...",
             "o": ["Tiap Rp1 iklan menghasilkan Rp2 penjualan", "Iklan rugi", "Tidak ada penjualan"], "a": 0},
            {"q": "CPC (Cost per Click) adalah...",
             "o": ["Biaya tiap klik iklan", "Biaya sewa toko", "Pajak tahunan"], "a": 0},
            {"q": "AOV (Average Order Value) berarti...",
             "o": ["Rata-rata nilai belanja per pembeli", "Jumlah follower", "Lama iklan tayang"], "a": 0},
            {"q": "Konversi dalam pemasaran digital adalah...",
             "o": ["Persentase pengunjung yang menjadi pembeli", "Jumlah like", "Durasi video"], "a": 0},
            {"q": "Marketplace adalah...",
             "o": ["Platform jual beli daring bertrafik besar", "Buku kas", "Pasar tradisional saja"], "a": 0},
            {"q": "Formula konten yang menjual mencakup...",
             "o": ["Masalah, solusi, bukti, ajakan bertindak", "Hanya menyembunyikan harga", "Tanpa tujuan"], "a": 0},
            {"q": "ROAS di bawah 1x menandakan...",
             "o": ["Iklan rugi", "Iklan sangat untung", "Iklan gratis"], "a": 0},
            {"q": "Pada kasus Bu Sari (pendapatan ~Rp3,67 juta, iklan Rp1,5 juta), ROAS sekitar...",
             "o": ["2,4x", "0,2x", "10x"], "a": 0},
            {"q": "Tahapan funnel pemasaran yang benar adalah...",
             "o": ["Awareness, tertarik, pertimbangan, beli, loyal", "Beli lalu lihat", "Loyal lalu awareness"], "a": 0},
            {"q": "Saran memulai iklan digital yang bijak adalah...",
             "o": ["Anggaran kecil dulu, ukur ROAS, lalu tingkatkan", "Langsung habiskan semua modal", "Tidak perlu mengukur"], "a": 0},
            {"q": "Etika jual beli daring menurut nilai profetik adalah...",
             "o": ["Jujur, deskripsi sesuai kenyataan, saling rela", "Melebih-lebihkan produk", "Menyembunyikan cacat"], "a": 0},
        ],
    },
    # ===================================================================== P10
    {
        "id": 10, "cpmk": 3, "prof": "amanah",
        "judul": "Manajemen Produksi & Operasi",
        "sub": "Sub-CPMK 10 · Mampu menjelaskan manajemen produksi dan operasi dalam UMKM",
        "ayat": "QS Hud: 85",
        "ayat_text": "Sempurnakanlah takaran dan timbangan dengan adil, dan janganlah merugikan manusia terhadap hak-hak mereka. Menjaga mutu produksi adalah menjaga hak pelanggan.",
        "sim": "hpp",
        "baca": """
### Pengantar

Produksi yang baik membuat produk berkualitas dengan biaya efisien. Di sinilah laba
sebenarnya dijaga: bukan hanya dari menjual mahal, tetapi dari memproduksi cerdas.

### Harga Pokok Produksi (HPP)

HPP adalah total biaya membuat produk. Tiga komponennya:
1. **Bahan baku**: bahan utama produk.
2. **Tenaga kerja langsung**: upah yang langsung terlibat produksi.
3. **Overhead pabrik**: biaya pendukung (listrik produksi, penyusutan alat, dll).

**HPP per unit = Total biaya produksi / Jumlah unit yang diproduksi.**

HPP per unit menjadi dasar menetapkan harga jual minimum agar tidak rugi.

### Efisiensi dan pengendalian mutu

- **Efisiensi**: menghasilkan output maksimal dengan sumber daya minimal, tanpa
  pemborosan bahan.
- **Quality control (QC)**: memastikan produk sesuai standar agar pelanggan puas dan
  tidak ada komplain.

### Manajemen persediaan (inventory)

Persediaan harus pas: jangan sampai **kehabisan stok** (kehilangan penjualan) atau
**menumpuk** (modal terkunci dan barang bisa rusak). Prinsip sederhana: pantau stok,
pesan ulang sebelum habis.

### Standarisasi proses

Agar mutu konsisten, proses dibuat baku: resep tetap, takaran tetap, langkah tetap.
Konsistensi inilah yang membuat pelanggan percaya dan kembali.

### Mini-kasus

Keripik Bu Sari mengeluarkan biaya bahan Rp6 juta, tenaga kerja Rp2,5 juta, dan overhead
Rp1,2 juta untuk 1.200 bungkus. Total biaya Rp9,7 juta, sehingga HPP per bungkus sekitar
Rp8.083. Dengan harga jual Rp18.000, ada ruang laba yang sehat selama mutu dijaga.

### Tips praktis

- Hitung HPP sebelum menetapkan harga; jangan menebak.
- Kurangi pemborosan bahan untuk menurunkan HPP tanpa menurunkan mutu.
- Jaga mutu konsisten; satu produk gagal bisa merusak kepercayaan.

> Nilai profetik (Amanah): menjaga mutu dan takaran yang benar adalah menjaga hak
> pelanggan dan kepercayaan yang diamanahkan kepada usaha.
""",
        "kuis": [
            {"q": "HPP adalah singkatan dari...",
             "o": ["Harga Pokok Produksi", "Harga Pasar Pesaing", "Hasil Penjualan Pribadi"], "a": 0},
            {"q": "Tiga komponen utama HPP adalah...",
             "o": ["Bahan baku, tenaga kerja, overhead", "Pajak, bunga, dividen", "Iklan, sewa, gaji direksi"], "a": 0},
            {"q": "Manajemen persediaan yang baik mencegah...",
             "o": ["Kehabisan stok atau penumpukan barang", "Pelanggan datang", "Produk laku"], "a": 0},
        ],
        "tugas": [
            {"q": "HPP adalah...",
             "o": ["Harga Pokok Produksi", "Harga Pasar Pesaing", "Hasil Penjualan Pribadi"], "a": 0},
            {"q": "Komponen HPP yang benar adalah...",
             "o": ["Bahan baku, tenaga kerja langsung, overhead", "Iklan, pajak, dividen", "Sewa rumah pribadi"], "a": 0},
            {"q": "HPP per unit dihitung dari...",
             "o": ["Total biaya produksi / jumlah unit", "Harga jual x unit", "Modal + utang"], "a": 0},
            {"q": "Fungsi HPP per unit adalah...",
             "o": ["Dasar menetapkan harga jual minimum", "Menghitung pajak hiburan", "Menentukan warna kemasan"], "a": 0},
            {"q": "Efisiensi produksi berarti...",
             "o": ["Output maksimal dengan sumber daya minimal", "Memboroskan bahan", "Menambah biaya tanpa hasil"], "a": 0},
            {"q": "Quality control (QC) bertujuan...",
             "o": ["Memastikan produk sesuai standar", "Menambah cacat", "Memperlambat tanpa alasan"], "a": 0},
            {"q": "Persediaan yang menumpuk berisiko...",
             "o": ["Modal terkunci dan barang bisa rusak", "Penjualan naik otomatis", "Bahan jadi gratis"], "a": 0},
            {"q": "Kehabisan stok mengakibatkan...",
             "o": ["Kehilangan penjualan", "Laba otomatis naik", "Pajak turun"], "a": 0},
            {"q": "Standarisasi proses (resep dan takaran tetap) menjaga...",
             "o": ["Mutu yang konsisten", "Harga yang berubah-ubah", "Pelanggan kabur"], "a": 0},
            {"q": "Pada kasus Bu Sari (total biaya Rp9,7 juta untuk 1.200 bungkus), HPP per bungkus sekitar...",
             "o": ["Rp8.083", "Rp18.000", "Rp1.200"], "a": 0},
            {"q": "Cara menurunkan HPP tanpa menurunkan mutu adalah...",
             "o": ["Mengurangi pemborosan bahan", "Menurunkan kualitas diam-diam", "Menaikkan gaji direksi"], "a": 0},
            {"q": "Overhead pabrik contohnya...",
             "o": ["Listrik produksi dan penyusutan alat", "Bahan baku utama", "Gaji pemilik untuk belanja rumah"], "a": 0},
        ],
    },
    # ===================================================================== P11
    {
        "id": 11, "cpmk": 3, "prof": "tabligh",
        "judul": "Manajemen SDM & Kapasitas Pelaku",
        "sub": "Sub-CPMK 11 · Mampu menerapkan manajemen SDM dan pengembangan kapasitas pelaku UMKM",
        "ayat": "QS Ali Imran: 159",
        "ayat_text": "Bermusyawarahlah dengan mereka dalam urusan itu. Mengelola tim dengan musyawarah dan kelembutan menumbuhkan loyalitas dan kerja yang baik.",
        "sim": "freeform",
        "baca": """
### Pengantar

Sehebat apa pun produk, yang menjalankannya tetap manusia. Mengelola orang dengan baik
membuat usaha tumbuh; mengabaikannya membuat usaha rapuh meski laku.

### SDM dalam konteks UMKM

UMKM sering bertumpu pada pemilik dan beberapa karyawan, kerap keluarga. Tantangannya:
pembagian tugas tidak jelas, perangkapan peran, dan minimnya pelatihan. Maka penataan SDM
yang sederhana pun sangat berdampak.

### Fungsi dasar manajemen SDM

1. **Rekrutmen**: memilih orang yang tepat sesuai kebutuhan.
2. **Pembagian tugas dan deskripsi kerja**: siapa mengerjakan apa.
3. **Pelatihan dan pengembangan**: meningkatkan keterampilan.
4. **Motivasi dan penghargaan**: menjaga semangat lewat apresiasi yang adil.
5. **Evaluasi kinerja**: menilai dan memperbaiki secara berkala.

### Pengembangan kapasitas pelaku UMKM

Kapasitas tidak hanya soal karyawan, tetapi juga pemiliknya. Cara meningkatkannya:
- Ikut **pelatihan** dan workshop (keuangan, pemasaran digital, produksi).
- **Pendampingan** dari mentor, inkubator kampus, atau dinas terkait.
- **Belajar dari sesama** lewat komunitas dan koperasi.

### Budaya kerja yang sehat

Lingkungan kerja yang adil, komunikasi terbuka, dan penghargaan atas usaha membuat
karyawan loyal dan produktif. Dalam Islam, pemimpin diteladankan bermusyawarah dan
lembut, bukan otoriter.

### Mini-kasus

Konveksi "Mitra Jaya" awalnya sering telat memenuhi pesanan karena semua keputusan ada di
pemilik. Setelah membagi peran (penjahit, QC, admin) dan melatih satu penyelia, ketepatan
pesanan meningkat dan pemilik bisa fokus mengembangkan pasar.

### Tips praktis

- Buat pembagian tugas jelas, walau tim kecil.
- Investasikan waktu untuk melatih, jangan hanya menyuruh.
- Hargai usaha karyawan; loyalitas lebih murah daripada terus merekrut baru.

> Nilai profetik (Tabligh): pemimpin yang baik menyampaikan arahan dengan jelas,
> bermusyawarah, dan menumbuhkan tim yang amanah.
""",
        "kuis": [
            {"q": "Pengembangan kapasitas pelaku UMKM dapat dilakukan lewat...",
             "o": ["Pelatihan dan pendampingan", "Melarang belajar", "Mengurangi latihan"], "a": 0},
            {"q": "Pembagian tugas yang jelas berguna untuk...",
             "o": ["Meningkatkan efektivitas kerja", "Membuat bingung", "Menambah konflik"], "a": 0},
            {"q": "Gaya kepemimpinan yang diteladankan dalam Islam adalah...",
             "o": ["Musyawarah dan lembut", "Otoriter", "Acuh tak acuh"], "a": 0},
        ],
        "tugas": [
            {"q": "Fungsi dasar manajemen SDM antara lain...",
             "o": ["Rekrutmen, pelatihan, evaluasi kinerja", "Menyembunyikan gaji", "Menghindari karyawan"], "a": 0},
            {"q": "Tantangan SDM khas UMKM adalah...",
             "o": ["Pembagian tugas tidak jelas dan perangkapan peran", "Terlalu banyak manajer", "Gaji selalu besar"], "a": 0},
            {"q": "Pengembangan kapasitas pelaku UMKM dilakukan dengan...",
             "o": ["Pelatihan, pendampingan, dan komunitas", "Berhenti belajar", "Menolak mentor"], "a": 0},
            {"q": "Deskripsi kerja (job description) berguna untuk...",
             "o": ["Menjelaskan siapa mengerjakan apa", "Menambah kebingungan", "Menaikkan pajak"], "a": 0},
            {"q": "Motivasi karyawan dapat ditingkatkan dengan...",
             "o": ["Penghargaan yang adil dan lingkungan baik", "Memotong upah sepihak", "Mengabaikan kesejahteraan"], "a": 0},
            {"q": "Evaluasi kinerja bertujuan...",
             "o": ["Menilai dan memperbaiki secara berkala", "Menghukum tanpa alasan", "Menghentikan pelatihan"], "a": 0},
            {"q": "Pada kasus 'Mitra Jaya', solusi keterlambatan pesanan adalah...",
             "o": ["Membagi peran dan melatih penyelia", "Memecat semua orang", "Menutup usaha"], "a": 0},
            {"q": "Budaya kerja sehat ditandai dengan...",
             "o": ["Keadilan, komunikasi terbuka, penghargaan", "Ancaman terus-menerus", "Diam tanpa arahan"], "a": 0},
            {"q": "Investasi melatih karyawan lebih baik daripada...",
             "o": ["Terus merekrut baru karena loyalitas rendah", "Memberi penghargaan", "Membagi tugas"], "a": 0},
            {"q": "Gaya kepemimpinan yang diteladankan adalah...",
             "o": ["Musyawarah dan lembut", "Otoriter dan kasar", "Lepas tangan"], "a": 0},
            {"q": "Rekrutmen yang baik berarti...",
             "o": ["Memilih orang tepat sesuai kebutuhan", "Asal merekrut", "Tidak pernah merekrut"], "a": 0},
            {"q": "Manfaat penataan SDM bagi pemilik UMKM adalah...",
             "o": ["Bisa fokus mengembangkan pasar", "Makin sibuk mengerjakan semua sendiri", "Kehilangan kendali mutu"], "a": 0},
        ],
    },
    # ===================================================================== P12
    {
        "id": 12, "cpmk": 4, "prof": "fathonah",
        "judul": "Inovasi Produk & Pengembangan",
        "sub": "Sub-CPMK 12 · Mampu menjelaskan inovasi produk dan strategi pengembangan UMKM",
        "ayat": "QS Al-Mulk: 15",
        "ayat_text": "Dialah yang menjadikan bumi mudah bagimu, maka jelajahilah penjurunya dan makanlah dari rezeki-Nya. Berinovasi mencari cara dan peluang baru adalah bagian dari ikhtiar.",
        "sim": "freeform",
        "baca": """
### Pengantar

Pasar terus berubah; selera, teknologi, dan pesaing bergerak. UMKM yang berhenti
berinovasi perlahan ditinggalkan. Inovasi bukan harus mahal, sering kali cukup cerdas.

### Apa itu inovasi?

Inovasi adalah **menciptakan nilai baru** yang dirasakan pelanggan. Bentuknya beragam:
- **Inovasi produk**: varian rasa, kualitas, fitur baru.
- **Inovasi kemasan**: lebih menarik, praktis, ramah lingkungan.
- **Inovasi layanan**: pengiriman cepat, layanan ramah, garansi.
- **Inovasi proses**: cara produksi lebih efisien.
- **Inovasi model bisnis**: langganan, paket bundling, kemitraan.

### Diferensiasi: tampil beda

Diferensiasi adalah membuat produk **berbeda dan punya keunikan** sehingga tidak hanya
bersaing di harga. UMKM yang berani tampil beda lebih tahan terhadap perang harga.

### Strategi pengembangan

- **Pengembangan produk**: menambah varian untuk pasar yang sama.
- **Pengembangan pasar**: menjual produk yang ada ke pasar baru (kota/segmen lain).
- **Kolaborasi**: menggandeng UMKM lain, kampus, atau komunitas.

### Uji coba inovasi lewat MVP

Sama seperti memulai usaha, inovasi sebaiknya diuji dulu dalam skala kecil (MVP) sebelum
diproduksi massal. Dengarkan umpan balik pelanggan, perbaiki, baru perbesar.

### Mini-kasus

Kerajinan "Rotan Indah" menambah varian tas anyaman warna pastel dan kemasan siap-hadiah
setelah melihat tren pasar wisata. Penjualan daring naik karena produk tampak lebih
kekinian, padahal bahan dasarnya sama.

### Tips praktis

- Amati keluhan dan keinginan pelanggan; di situ benih inovasi.
- Uji inovasi dalam skala kecil sebelum besar-besaran.
- Jangan bersaing hanya di harga; carilah keunikan.

> Nilai profetik (Fathonah): berinovasi adalah ikhtiar cerdas menjelajahi peluang rezeki
> yang Allah hamparkan, tanpa meninggalkan kejujuran.
""",
        "kuis": [
            {"q": "Inovasi produk pada UMKM dapat berupa...",
             "o": ["Varian rasa, kemasan, atau layanan baru", "Menurunkan kualitas", "Meniru tanpa izin"], "a": 0},
            {"q": "Diferensiasi berarti...",
             "o": ["Membuat produk berbeda dan punya keunikan", "Membuat produk persis sama dengan pesaing", "Menghapus semua fitur"], "a": 0},
            {"q": "Inovasi sebaiknya diuji dulu lewat...",
             "o": ["Skala kecil (MVP)", "Produksi massal langsung", "Tanpa umpan balik"], "a": 0},
        ],
        "tugas": [
            {"q": "Inti dari inovasi adalah...",
             "o": ["Menciptakan nilai baru yang dirasakan pelanggan", "Menurunkan kualitas", "Menaikkan pajak"], "a": 0},
            {"q": "Contoh inovasi kemasan adalah...",
             "o": ["Kemasan lebih menarik, praktis, ramah lingkungan", "Menghapus merek", "Menyembunyikan produk"], "a": 0},
            {"q": "Inovasi proses berkaitan dengan...",
             "o": ["Cara produksi yang lebih efisien", "Warna seragam", "Jadwal libur"], "a": 0},
            {"q": "Diferensiasi membuat UMKM lebih tahan terhadap...",
             "o": ["Perang harga", "Pelanggan setia", "Inovasi"], "a": 0},
            {"q": "Pengembangan pasar berarti...",
             "o": ["Menjual produk yang ada ke pasar baru", "Menutup pasar lama", "Menghapus produk"], "a": 0},
            {"q": "Pengembangan produk berarti...",
             "o": ["Menambah varian untuk pasar yang sama", "Berhenti berproduksi", "Meniru pesaing persis"], "a": 0},
            {"q": "Inovasi model bisnis contohnya...",
             "o": ["Langganan, bundling, kemitraan", "Menaikkan harga acak", "Menyembunyikan harga"], "a": 0},
            {"q": "Sebelum produksi massal, inovasi sebaiknya...",
             "o": ["Diuji skala kecil (MVP) dan dengar umpan balik", "Langsung diproduksi banyak", "Tidak diuji"], "a": 0},
            {"q": "Pada kasus 'Rotan Indah', inovasinya berupa...",
             "o": ["Varian warna pastel dan kemasan siap-hadiah", "Mengganti bahan jadi plastik murah", "Menutup toko daring"], "a": 0},
            {"q": "Sumber ide inovasi yang baik adalah...",
             "o": ["Keluhan dan keinginan pelanggan", "Menebak tanpa data", "Mengabaikan pasar"], "a": 0},
            {"q": "Bersaing hanya di harga berisiko...",
             "o": ["Margin tergerus dan mudah dikalahkan", "Selalu menang", "Tidak ada risiko"], "a": 0},
            {"q": "Kolaborasi sebagai strategi pengembangan berarti...",
             "o": ["Menggandeng UMKM lain, kampus, komunitas", "Memusuhi semua pihak", "Bekerja sendiri terus"], "a": 0},
        ],
    },
    # ===================================================================== P13
    {
        "id": 13, "cpmk": 4, "prof": "fathonah",
        "judul": "Digitalisasi & UMKM Go Global",
        "sub": "Sub-CPMK 13 · Mampu menjelaskan digitalisasi, transformasi bisnis, dan UMKM go global",
        "ayat": "QS Al-Hujurat: 13",
        "ayat_text": "Kami menjadikan kamu berbangsa-bangsa dan bersuku-suku agar saling mengenal. Memperluas usaha ke pasar global adalah bentuk saling mengenal dan bermanfaat.",
        "sim": "freeform",
        "baca": """
### Pengantar

Digitalisasi bukan sekadar punya akun media sosial, melainkan mengubah cara usaha bekerja
agar lebih efisien, terukur, dan menjangkau lebih luas, bahkan sampai mancanegara.

### Tingkatan digitalisasi UMKM

1. **Hadir digital**: punya media sosial dan WhatsApp Business.
2. **Transaksi digital**: menerima pembayaran digital (QRIS, dompet digital) dan jualan di
   marketplace.
3. **Operasi digital**: mencatat penjualan, stok, dan keuangan dengan aplikasi.
4. **Berbasis data**: mengambil keputusan dari data penjualan dan perilaku pelanggan.

### Pembayaran digital

**QRIS** menyatukan berbagai dompet digital dalam satu kode, memudahkan UMKM menerima
pembayaran nontunai. Ini meningkatkan kepercayaan pembeli dan mempermudah pencatatan.

### Transformasi bisnis

Transformasi berarti mengubah model, bukan hanya alat. Contohnya warung yang dulu hanya
melayani sekitar, kini menerima pesanan daring, mencatat stok digital, dan menjangkau
pelanggan antarkota.

### UMKM go global (ekspor)

Menembus pasar internasional menuntut: kualitas dan kemasan standar ekspor, legalitas dan
sertifikasi (Halal, izin edar), pemahaman selera pasar tujuan, serta memanfaatkan
**agregator ekspor** dan platform lintas negara. Produk seperti kopi, kerajinan, dan
makanan olahan punya peluang besar.

### Mini-kasus

Kopi "Lampung Sekepal" mulai mencatat penjualan dengan aplikasi, menerima QRIS, lalu
menembus ekspor lewat agregator setelah memperbaiki konsistensi mutu dan kemasan. Langkah
digital membuat datanya rapi sehingga siap menghadapi pembeli luar negeri.

### Tips praktis

- Naik tingkat digital secara bertahap; mulai dari yang paling mudah.
- Gunakan QRIS agar transaksi tercatat otomatis.
- Untuk ekspor, utamakan konsistensi mutu dan legalitas sebelum mengejar volume.

> Nilai profetik (Fathonah): digitalisasi dan go global adalah ikhtiar memperluas manfaat
> usaha agar dikenal lebih banyak orang, dengan tetap menjaga kejujuran dan kualitas.
""",
        "kuis": [
            {"q": "Transformasi digital UMKM ditandai antara lain dengan...",
             "o": ["Pemanfaatan aplikasi dan pembayaran digital", "Menolak teknologi", "Kembali ke manual total"], "a": 0},
            {"q": "QRIS berfungsi untuk...",
             "o": ["Menerima pembayaran nontunai dari berbagai dompet digital", "Mengganti KTP", "Membayar pajak otomatis"], "a": 0},
            {"q": "UMKM go global berarti...",
             "o": ["Menembus pasar internasional", "Menutup usaha", "Hanya melayani satu desa"], "a": 0},
        ],
        "tugas": [
            {"q": "Tingkat awal digitalisasi UMKM adalah...",
             "o": ["Hadir digital lewat media sosial dan WhatsApp", "Langsung ekspor", "Berbasis big data"], "a": 0},
            {"q": "QRIS adalah...",
             "o": ["Kode pembayaran yang menyatukan berbagai dompet digital", "Aplikasi game", "Surat izin usaha"], "a": 0},
            {"q": "Manfaat QRIS bagi UMKM antara lain...",
             "o": ["Transaksi tercatat dan kepercayaan pembeli naik", "Pajak otomatis nol", "Pelanggan berkurang"], "a": 0},
            {"q": "Digitalisasi tingkat 'berbasis data' berarti...",
             "o": ["Mengambil keputusan dari data penjualan dan pelanggan", "Menebak tanpa data", "Menolak mencatat"], "a": 0},
            {"q": "Transformasi bisnis berbeda dari sekadar ganti alat karena...",
             "o": ["Mengubah model dan cara kerja usaha", "Hanya mengganti logo", "Tidak mengubah apa pun"], "a": 0},
            {"q": "Syarat penting UMKM go global adalah...",
             "o": ["Mutu dan kemasan standar ekspor serta legalitas", "Harga termurah meski rugi", "Tanpa sertifikasi"], "a": 0},
            {"q": "Agregator ekspor membantu UMKM...",
             "o": ["Menembus pasar lintas negara", "Menutup pasar lokal", "Menghindari pembeli"], "a": 0},
            {"q": "Produk Indonesia yang berpeluang ekspor antara lain...",
             "o": ["Kopi, kerajinan, makanan olahan", "Pesawat tempur", "Reaktor nuklir"], "a": 0},
            {"q": "Pada kasus 'Lampung Sekepal', kunci menembus ekspor adalah...",
             "o": ["Konsistensi mutu, kemasan, dan data rapi", "Menurunkan mutu", "Berhenti mencatat"], "a": 0},
            {"q": "Saran menaikkan tingkat digital UMKM adalah...",
             "o": ["Bertahap, mulai dari yang paling mudah", "Sekaligus semua tanpa persiapan", "Tidak perlu sama sekali"], "a": 0},
            {"q": "Operasi digital mencakup...",
             "o": ["Mencatat penjualan, stok, keuangan dengan aplikasi", "Hanya pasang spanduk", "Menolak teknologi"], "a": 0},
            {"q": "Untuk ekspor, sebelum mengejar volume sebaiknya diutamakan...",
             "o": ["Konsistensi mutu dan legalitas", "Banyak utang", "Mengabaikan selera pasar tujuan"], "a": 0},
        ],
    },
    # ===================================================================== P14
    {
        "id": 14, "cpmk": 4, "prof": "tabligh",
        "judul": "Proposal Pengembangan UMKM Berbasis Riset",
        "sub": "Sub-CPMK 14 · Mampu merancang dan mempresentasikan proposal pengembangan UMKM berbasis riset",
        "ayat": "QS At-Taubah: 105",
        "ayat_text": "Bekerjalah kamu, maka Allah dan Rasul-Nya serta orang-orang beriman akan melihat pekerjaanmu. Setiap usaha dan proposal yang sungguh-sungguh akan dinilai.",
        "sim": "swot",
        "baca": """
### Pengantar

Pertemuan ini menyatukan semua yang kamu pelajari menjadi sebuah proposal pengembangan
UMKM nyata, lengkap dengan data lapangan, analisis, dan rekomendasi yang dipresentasikan.

### Apa itu proposal pengembangan UMKM?

Dokumen yang berisi **analisis kondisi UMKM** dan **usulan langkah pengembangan** yang
didasarkan pada data, bukan sekadar perasaan. Ini bentuk akhir dari CPMK 4.

### Kerangka proposal yang baik

1. **Pendahuluan**: latar belakang, profil UMKM, tujuan.
2. **Metode**: bagaimana data dikumpulkan (wawancara, observasi, angka penjualan).
3. **Analisis**: kondisi keuangan, pemasaran, produksi, SDM, dan **analisis SWOT**.
4. **Rekomendasi**: usulan konkret berbasis temuan.
5. **Rencana aksi**: langkah, jadwal, dan perkiraan biaya.

### Analisis SWOT

- **Strength (Kekuatan)**: keunggulan internal.
- **Weakness (Kelemahan)**: kekurangan internal.
- **Opportunity (Peluang)**: faktor luar yang menguntungkan.
- **Threat (Ancaman)**: faktor luar yang membahayakan.

Strategi disusun dengan memanfaatkan kekuatan untuk menangkap peluang, sambil menutup
kelemahan dan mengantisipasi ancaman.

### Pengumpulan data lapangan

Data membuat rekomendasi kuat. Lakukan wawancara pemilik, amati proses, dan kumpulkan
angka penjualan. Rekomendasi tanpa data hanyalah tebakan.

### Mempresentasikan dengan meyakinkan

Presentasi yang baik: jelas, runtut, didukung data dan visual, serta mampu menjawab
pertanyaan. Latih **pitch singkat**: sampaikan masalah, solusi, dan kebutuhan dukungan
dalam waktu singkat namun meyakinkan.

### Mini-kasus

Sebuah kelompok meneliti keripik Bu Sari: lewat wawancara dan data penjualan, mereka
menemukan kelemahan di kemasan dan pencatatan. Rekomendasinya konkret: perbaiki kemasan,
pakai QRIS, dan ajukan KUR mikro. Karena berbasis data, usulannya meyakinkan saat
dipresentasikan.

### Tips praktis

- Mulai dari masalah nyata UMKM, bukan dari keinginan sendiri.
- Dukung setiap rekomendasi dengan data dan analisis SWOT.
- Latih presentasi dan siapkan jawaban atas kemungkinan pertanyaan.

> Nilai profetik (Tabligh): proposal dan presentasi yang baik adalah seni menyampaikan
> gagasan dengan jujur, jelas, dan meyakinkan, agar bermanfaat bagi UMKM yang dibantu.
""",
        "kuis": [
            {"q": "SWOT terdiri dari...",
             "o": ["Strength, Weakness, Opportunity, Threat", "Sale, Win, Open, Top", "Stok, Warna, Order, Toko"], "a": 0},
            {"q": "Rekomendasi dalam proposal sebaiknya berdasar...",
             "o": ["Data dan temuan lapangan", "Perasaan semata", "Tebakan"], "a": 0},
            {"q": "Inti dari pitch singkat adalah menyampaikan...",
             "o": ["Masalah, solusi, dan kebutuhan dukungan", "Riwayat hidup lengkap", "Daftar semua teman"], "a": 0},
        ],
        "tugas": [
            {"q": "SWOT terdiri dari...",
             "o": ["Strength, Weakness, Opportunity, Threat", "Sale, Win, Open, Top", "Stok, Warna, Order, Toko"], "a": 0},
            {"q": "Strength dan Weakness merupakan faktor...",
             "o": ["Internal usaha", "Eksternal saja", "Tidak ada hubungannya"], "a": 0},
            {"q": "Opportunity dan Threat merupakan faktor...",
             "o": ["Eksternal usaha", "Internal saja", "Warna kemasan"], "a": 0},
            {"q": "Proposal pengembangan UMKM yang baik berbasis...",
             "o": ["Data dan temuan lapangan", "Perasaan semata", "Tebakan acak"], "a": 0},
            {"q": "Bagian 'Metode' dalam proposal menjelaskan...",
             "o": ["Cara data dikumpulkan", "Daftar lagu", "Jam istirahat"], "a": 0},
            {"q": "Strategi SWOT yang tepat adalah...",
             "o": ["Pakai kekuatan untuk tangkap peluang, tutup kelemahan", "Abaikan semua faktor", "Hanya melihat ancaman"], "a": 0},
            {"q": "Pengumpulan data lapangan dapat berupa...",
             "o": ["Wawancara, observasi, angka penjualan", "Menebak di rumah", "Menyalin proposal lain"], "a": 0},
            {"q": "Inti pitch singkat adalah...",
             "o": ["Masalah, solusi, dan kebutuhan dukungan", "Riwayat hidup lengkap", "Daftar teman"], "a": 0},
            {"q": "Pada kasus keripik Bu Sari, rekomendasi berbasis data berupa...",
             "o": ["Perbaiki kemasan, pakai QRIS, ajukan KUR mikro", "Tutup usaha", "Naikkan harga 10 kali lipat tanpa alasan"], "a": 0},
            {"q": "Presentasi yang meyakinkan dicirikan oleh...",
             "o": ["Jelas, runtut, didukung data, mampu menjawab pertanyaan", "Bertele-tele tanpa data", "Membaca tanpa persiapan"], "a": 0},
            {"q": "Urutan kerangka proposal yang tepat adalah...",
             "o": ["Pendahuluan, metode, analisis, rekomendasi, rencana aksi", "Rekomendasi lalu pendahuluan", "Tanpa metode dan analisis"], "a": 0},
            {"q": "Rencana aksi dalam proposal memuat...",
             "o": ["Langkah, jadwal, dan perkiraan biaya", "Daftar pesaing pribadi", "Warna seragam"], "a": 0},
        ],
    },
]


def get_pertemuan(pid):
    for p in PERTEMUAN:
        if p["id"] == pid:
            return p
    return None
