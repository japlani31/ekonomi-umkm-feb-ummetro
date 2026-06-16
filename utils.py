# -*- coding: utf-8 -*-
"""
Komponen bersama: tema visual, identitas mahasiswa, dan pembuat PDF.
Dipakai oleh app.py dan seluruh halaman di folder pages/.
Dosen: Ardiansyah Japlani, S.E., M.B.A. - FEB Universitas Muhammadiyah Metro.
"""
import hashlib
import io
from datetime import datetime

import streamlit as st
from fpdf import FPDF

INSTITUSI = "Mahasiswa Fakultas Ekonomi dan Bisnis UM Metro"
MK_DEFAULT = "Ekonomi UMKM"
DOSEN = "Ardiansyah Japlani, S.E., M.B.A."

# Salt untuk token verifikasi sertifikat. Nilai yang SAMA harus dipakai di
# apps_script.gs (konstanta SALT) agar QR bisa diverifikasi dosen.
SALT_DEFAULT = "umkm-ardiansyah-2026"

# ----------------------------------------------------------------------------
# TEMA / CSS
# ----------------------------------------------------------------------------
def set_page(judul, ikon="📦"):
    """Konfigurasi halaman + suntik CSS. Panggil paling awal di tiap halaman."""
    st.set_page_config(page_title=f"{judul} · Ekonomi UMKM",
                       page_icon=ikon, layout="wide",
                       initial_sidebar_state="expanded")
    inject_css()


def inject_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

html, body, [class*="css"], .stMarkdown, p, li, span, label {
    font-family: 'Plus Jakarta Sans', sans-serif;
}
h1, h2, h3, h4 { font-family: 'Space Grotesk', sans-serif; letter-spacing: -0.01em; }

.stApp { background:
    radial-gradient(1200px 500px at 100% -10%, #efe9ff 0%, transparent 55%),
    radial-gradient(900px 400px at -10% 0%, #e6fbff 0%, transparent 50%),
    #f7f7fb; }

/* Materi: lebar baca nyaman, jarak antarbaris longgar supaya tidak tabrakan */
.materi-box { background:#fff; border:1px solid #ece9f6; border-radius:18px;
    padding:1.6rem 1.9rem; box-shadow:0 6px 24px rgba(70,50,160,.06);
    line-height:1.75; font-size:1.02rem; color:#26243a; }
.materi-box h3 { margin-top:1.4rem; color:#4b2fd6; }
.materi-box blockquote { border-left:4px solid #7c5cff; background:#f6f3ff;
    padding:.8rem 1.1rem; border-radius:10px; color:#3a3358; margin:1.1rem 0; }
.materi-box ul { margin:.4rem 0 .9rem 0; }

.hero { background:linear-gradient(120deg,#6C4DF6,#9b6bff 55%,#4cc9f0);
    border-radius:24px; padding:2.4rem 2.2rem; color:#fff;
    box-shadow:0 18px 50px rgba(108,77,246,.28); }
.hero h1 { color:#fff; font-size:2.5rem; margin:0; line-height:1.12; }
.hero p { color:rgba(255,255,255,.92); font-size:1.08rem; margin:.6rem 0 0; max-width:54ch; }

.chip { display:inline-block; background:rgba(255,255,255,.18); color:#fff;
    border:1px solid rgba(255,255,255,.35); border-radius:999px;
    padding:.28rem .85rem; font-size:.82rem; font-weight:600; margin:.2rem .3rem .2rem 0; }

.card { background:#fff; border:1px solid #ece9f6; border-radius:18px;
    padding:1.3rem 1.4rem; box-shadow:0 6px 20px rgba(70,50,160,.05); height:100%; }
.card h4 { margin:.2rem 0 .4rem; color:#2a2745; }
.card .ic { font-size:1.8rem; }
.card small { color:#6b6786; }

.pill { display:inline-block; border-radius:999px; padding:.22rem .7rem;
    font-size:.74rem; font-weight:700; }
.pill-cpmk { background:#eef0ff; color:#4338ca; }
.pill-prof { background:#fff2e8; color:#c2410c; }

.ayat { background:linear-gradient(120deg,#fff7ed,#fef3c7); border:1px solid #fde68a;
    border-radius:14px; padding:1rem 1.2rem; color:#7c5310; font-size:.98rem; }

.timer-ok   { background:#e8fff1; color:#067a4b; border:1px solid #b6f0d0;
    border-radius:14px; padding:.7rem 1rem; font-weight:700; font-size:1.25rem; text-align:center; }
.timer-warn { background:#fff1f1; color:#c01b1b; border:1px solid #ffc9c9;
    border-radius:14px; padding:.7rem 1rem; font-weight:700; font-size:1.25rem; text-align:center; }

div.stButton > button { border-radius:12px; font-weight:700; border:0;
    background:linear-gradient(120deg,#6C4DF6,#8b5cf6); color:#fff; padding:.55rem 1.1rem; }
div.stButton > button:hover { filter:brightness(1.07); }

section[data-testid="stSidebar"] { background:#ffffff; border-right:1px solid #ece9f6; }

/* Mode ujian: cegah blok/salin teks agar tidak mudah ditempel ke AI */
.lock-copy, .lock-copy * {
    -webkit-user-select:none; -moz-user-select:none; -ms-user-select:none; user-select:none;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# AKSESIBILITAS (perbesar teks, kontras tinggi, hemat data)
# ----------------------------------------------------------------------------
def pengaturan_sidebar():
    """Kontrol aksesibilitas. Simpan pilihan di session_state & suntik CSS dinamis."""
    ss = st.session_state
    ss.setdefault("ukuran_teks", 100)
    ss.setdefault("kontras", False)
    ss.setdefault("hemat", False)
    with st.sidebar:
        with st.expander("⚙️ Aksesibilitas"):
            ss["ukuran_teks"] = st.select_slider(
                "Ukuran teks", options=[90, 100, 110, 125, 140],
                value=ss["ukuran_teks"], format_func=lambda x: f"{x}%")
            ss["kontras"] = st.toggle("Kontras tinggi", value=ss["kontras"],
                                      help="Teks lebih gelap & tebal untuk keterbacaan.")
            ss["hemat"] = st.toggle("Mode hemat data", value=ss["hemat"],
                                    help="Sembunyikan grafik berat agar ringan di sinyal lemah.")
    skala = ss["ukuran_teks"] / 100
    css = f"""<style>
    html, .stApp {{ font-size: {skala*100:.0f}%; }}
    .materi-box {{ font-size: {1.02*skala:.2f}rem; }}
    </style>"""
    if ss["kontras"]:
        css += """<style>
        .stApp { background:#ffffff !important; }
        .materi-box, .card, p, li, span, label, .stMarkdown { color:#0a0a14 !important; }
        .materi-box { border-color:#0a0a14 !important; }
        </style>"""
    st.markdown(css, unsafe_allow_html=True)


def hemat_data():
    return st.session_state.get("hemat", False)


# ----------------------------------------------------------------------------
# VERIFIKASI SERTIFIKAT (token + QR)
# ----------------------------------------------------------------------------
def _salt():
    try:
        return st.secrets.get("VERIFIKASI_SALT", SALT_DEFAULT)
    except Exception:
        return SALT_DEFAULT


def buat_token(npm, kegiatan, skor, tanggal):
    """Token ringkas tahan-pemalsuan dari data + salt rahasia."""
    bahan = f"{npm}|{kegiatan}|{round(float(skor))}|{tanggal}|{_salt()}"
    return hashlib.sha256(bahan.encode()).hexdigest()[:10].upper()


def _url_verifikasi(npm, kegiatan, skor, tanggal, token):
    try:
        base = st.secrets.get("APPS_SCRIPT_URL", "").strip()
    except Exception:
        base = ""
    if not base:
        return f"VERIFIKASI UMKM | NPM:{npm} | {kegiatan} | Nilai:{round(float(skor))} | {tanggal} | Token:{token}"
    from urllib.parse import urlencode
    q = urlencode({"verifikasi": 1, "npm": npm, "keg": kegiatan,
                   "skor": round(float(skor)), "tgl": tanggal, "token": token})
    return f"{base}?{q}"


def _qr_png(data, scale=4):
    import segno
    buf = io.BytesIO()
    segno.make(data, error="m").save(buf, kind="png", scale=scale, border=2)
    buf.seek(0)
    return buf


# ----------------------------------------------------------------------------
# IDENTITAS MAHASISWA (dipakai untuk PDF & rekap nilai)
# ----------------------------------------------------------------------------
def identitas_sidebar(wajib=False):
    """Tampilkan form identitas di sidebar dan kembalikan dict identitas.
    Jika wajib=True, beri tanda jika nama/NPM masih kosong."""
    ss = st.session_state
    ss.setdefault("nama", "")
    ss.setdefault("npm", "")
    ss.setdefault("semester", "2")
    ss.setdefault("mk", MK_DEFAULT)

    with st.sidebar:
        st.markdown("### 🪪 Identitas Mahasiswa")
        ss["nama"] = st.text_input("Nama lengkap", value=ss["nama"], placeholder="cth: Aisyah Putri")
        ss["npm"] = st.text_input("NPM", value=ss["npm"], placeholder="cth: 23110001")
        c1, c2 = st.columns(2)
        ss["semester"] = c1.text_input("Semester", value=ss["semester"])
        ss["mk"] = c2.text_input("Mata Kuliah", value=ss["mk"])
        st.caption(f"🏛️ {INSTITUSI}")
        if wajib and (not ss["nama"].strip() or not ss["npm"].strip()):
            st.warning("Isi Nama dan NPM dulu ya sebelum mulai.")
    return get_identitas()


def get_identitas():
    ss = st.session_state
    return {
        "nama": ss.get("nama", "").strip(),
        "npm": ss.get("npm", "").strip(),
        "semester": ss.get("semester", "2").strip(),
        "mk": ss.get("mk", MK_DEFAULT).strip(),
        "institusi": INSTITUSI,
    }


def identitas_lengkap():
    i = get_identitas()
    return bool(i["nama"]) and bool(i["npm"])


# ----------------------------------------------------------------------------
# PEMBUAT PDF
# ----------------------------------------------------------------------------
def _s(teks):
    """Bersihkan karakter yang tidak didukung font dasar PDF (latin-1)."""
    if teks is None:
        return ""
    teks = str(teks)
    ganti = {"“": '"', "”": '"', "‘": "'", "’": "'", "–": "-", "—": "-",
             "•": "-", "→": "->", "…": "...", "Rp": "Rp", " ": " "}
    for a, b in ganti.items():
        teks = teks.replace(a, b)
    return teks.encode("latin-1", "replace").decode("latin-1")


class _PDF(FPDF):
    judul_dok = "Dokumen Ekonomi UMKM"

    def header(self):
        self.set_fill_color(108, 77, 246)
        self.rect(0, 0, 210, 26, "F")
        self.set_y(7)
        self.set_font("Helvetica", "B", 15)
        self.set_text_color(255, 255, 255)
        self.cell(0, 8, _s(self.judul_dok), align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 9)
        self.cell(0, 5, _s("Fakultas Ekonomi dan Bisnis - Universitas Muhammadiyah Metro"),
                  align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(8)
        self.set_text_color(30, 30, 46)

    def footer(self):
        self.set_y(-14)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(130, 130, 150)
        waktu = datetime.now().strftime("%d %B %Y %H:%M")
        self.cell(0, 6, _s(f"Dibuat otomatis pada {waktu}  |  Dosen: {DOSEN}  |  Hal. {self.page_no()}"),
                  align="C")


def _blok_identitas(pdf, identitas, judul_kegiatan):
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(238, 240, 255)
    pdf.cell(0, 8, _s(judul_kegiatan), fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    baris = [
        ("Nama", identitas.get("nama") or "-"),
        ("NPM", identitas.get("npm") or "-"),
        ("Semester", identitas.get("semester") or "-"),
        ("Mata Kuliah", identitas.get("mk") or MK_DEFAULT),
        ("Keterangan", identitas.get("institusi") or INSTITUSI),
    ]
    for k, v in baris:
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(34, 7, _s(k))
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(0, 7, _s(f": {v}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)


def pdf_simulasi(identitas, judul_sim, ringkasan_baris, catatan="", judul_dok="Hasil Simulasi UMKM"):
    """ringkasan_baris: list of (label, nilai). Kembalikan bytes PDF."""
    pdf = _PDF()
    pdf.judul_dok = judul_dok
    pdf.add_page()
    _blok_identitas(pdf, identitas, judul_sim)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(246, 243, 255)
    pdf.cell(0, 8, _s("Ringkasan Hasil"), fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    for label, nilai in ringkasan_baris:
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(70, 7, _s(label), border="B")
        pdf.set_font("Helvetica", "", 10)
        pdf.multi_cell(0, 7, _s(str(nilai)), border="B", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    if catatan:
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(0, 8, _s("Catatan / Interpretasi"), new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 10)
        pdf.multi_cell(0, 6, _s(catatan))

    return bytes(pdf.output())


def pdf_proyek(info, rubrik_rows, total, catatan=""):
    """Lembar sampul + rubrik penilaian proyek kelompok.
    info: dict berisi kelompok, anggota, judul, umkm, kelas.
    rubrik_rows: list of (kriteria, bobot%, skor0-100, nilai_terbobot)."""
    pdf = _PDF()
    pdf.judul_dok = "Lembar Proyek Pengembangan UMKM"
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(238, 240, 255)
    pdf.cell(0, 8, _s("Identitas Proyek Kelompok"), fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    for k, v in [("Kelompok", info.get("kelompok", "-")), ("Judul Proyek", info.get("judul", "-")),
                 ("UMKM Dianalisis", info.get("umkm", "-")), ("Kelas/Semester", info.get("kelas", "-"))]:
        pdf.set_font("Helvetica", "B", 10); pdf.cell(40, 7, _s(k))
        pdf.set_font("Helvetica", "", 10); pdf.multi_cell(0, 7, _s(f": {v}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 10); pdf.cell(40, 7, _s("Anggota"))
    pdf.set_font("Helvetica", "", 10); pdf.multi_cell(0, 7, _s(f": {info.get('anggota','-')}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(246, 243, 255)
    pdf.cell(0, 8, _s("Rubrik Penilaian Proyek"), fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(95, 7, _s("Kriteria"), border=1)
    pdf.cell(25, 7, _s("Bobot"), border=1, align="C")
    pdf.cell(30, 7, _s("Skor"), border=1, align="C")
    pdf.cell(0, 7, _s("Terbobot"), border=1, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9)
    for kriteria, bobot, skor, terbobot in rubrik_rows:
        pdf.cell(95, 7, _s(kriteria), border=1)
        pdf.cell(25, 7, _s(f"{bobot}%"), border=1, align="C")
        pdf.cell(30, 7, _s(f"{skor}"), border=1, align="C")
        pdf.cell(0, 7, _s(f"{terbobot:.1f}"), border=1, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(108, 77, 246)
    pdf.cell(0, 9, _s(f"NILAI PROYEK (self-assessment): {total:.1f}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(30, 30, 46)
    pdf.ln(2)
    if catatan:
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(0, 5.5, _s(catatan))
    pdf.ln(2)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 140)
    pdf.multi_cell(0, 5, _s("Nilai ini adalah penilaian mandiri kelompok sebagai bahan refleksi. "
                            "Nilai akhir proyek tetap ditentukan dosen."))
    return bytes(pdf.output())


def pdf_nilai(identitas, judul_kegiatan, skor, benar, total, rincian=None):
    """PDF bukti pengerjaan Tugas/UAS dengan nilai."""
    pdf = _PDF()
    pdf.judul_dok = "Bukti Pengerjaan & Nilai"
    pdf.add_page()
    _blok_identitas(pdf, identitas, judul_kegiatan)

    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(108, 77, 246)
    pdf.cell(0, 12, _s(f"NILAI: {skor:.0f}  ({benar} dari {total} benar)"),
             new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(30, 30, 46)
    pdf.ln(2)

    if rincian:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_fill_color(246, 243, 255)
        pdf.cell(0, 8, _s("Rincian Jawaban"), fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 9)
        for idx, item in enumerate(rincian, 1):
            tanda = "BENAR" if item["benar"] else "SALAH"
            pdf.multi_cell(0, 5.5, _s(f"{idx}. {item['q']}  [{tanda}]"),
                           new_x="LMARGIN", new_y="NEXT")
            pdf.set_text_color(110, 110, 130)
            pdf.multi_cell(0, 5, _s(f"   Jawaban kamu: {item['jawab']}"),
                           new_x="LMARGIN", new_y="NEXT")
            pdf.set_text_color(30, 30, 46)
        pdf.ln(2)

    # ----- Sertifikat verifikasi ber-QR -----
    tanggal = datetime.now().strftime("%Y-%m-%d")
    token = buat_token(identitas.get("npm", ""), judul_kegiatan, skor, tanggal)
    data_qr = _url_verifikasi(identitas.get("npm", ""), judul_kegiatan, skor, tanggal, token)

    if pdf.get_y() > 235:
        pdf.add_page()
    y0 = max(pdf.get_y(), 230)
    pdf.set_draw_color(108, 77, 246)
    pdf.set_line_width(0.4)
    pdf.rect(10, y0, 190, 46)
    try:
        pdf.image(_qr_png(data_qr), x=14, y=y0 + 4, w=38, h=38)
    except Exception:
        pass
    pdf.set_xy(56, y0 + 6)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(108, 77, 246)
    pdf.cell(0, 6, _s("SERTIFIKAT VERIFIKASI"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(56)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(40, 40, 60)
    pdf.multi_cell(140, 5, _s(f"Kode verifikasi: {token}\n"
                              f"Pindai QR untuk memeriksa keaslian dokumen ini ke sistem dosen. "
                              f"Tanggal terbit: {tanggal}."))
    pdf.set_xy(56, y0 + 34)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 140)
    pdf.multi_cell(140, 4, _s("Dokumen sah bila kode cocok dengan catatan pada Google Sheet dosen."))
    pdf.set_text_color(30, 30, 46)
    return bytes(pdf.output())


def pdf_materi(judul, teks_markdown, sub=""):
    """Ekspor materi bacaan satu pertemuan menjadi PDF rapi."""
    pdf = _PDF()
    pdf.judul_dok = "Materi Ekonomi UMKM"
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(75, 47, 214)
    pdf.multi_cell(0, 8, _s(judul), new_x="LMARGIN", new_y="NEXT")
    if sub:
        pdf.set_font("Helvetica", "I", 9)
        pdf.set_text_color(110, 110, 130)
        pdf.multi_cell(0, 5, _s(sub), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_text_color(30, 30, 46)
    for raw in teks_markdown.strip().split("\n"):
        ln = raw.strip()
        if not ln:
            pdf.ln(2)
            continue
        if ln.startswith("### "):
            pdf.set_font("Helvetica", "B", 12)
            pdf.set_text_color(75, 47, 214)
            pdf.multi_cell(0, 7, _s(ln[4:]), new_x="LMARGIN", new_y="NEXT")
            pdf.set_text_color(30, 30, 46)
        elif ln.startswith(">"):
            pdf.set_font("Helvetica", "I", 10)
            pdf.set_text_color(90, 80, 130)
            pdf.multi_cell(0, 6, _s(ln.lstrip("> ")), new_x="LMARGIN", new_y="NEXT")
            pdf.set_text_color(30, 30, 46)
        elif ln.startswith("- "):
            pdf.set_font("Helvetica", "", 10.5)
            pdf.multi_cell(0, 6, _s("  - " + ln[2:].replace("**", "")), new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.set_font("Helvetica", "", 10.5)
            pdf.multi_cell(0, 6, _s(ln.replace("**", "")), new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def tombol_unduh_pdf(data_bytes, nama_file, label="📥 Unduh PDF"):
    st.download_button(label, data=data_bytes, file_name=nama_file,
                       mime="application/pdf", width='stretch')


def nama_file(identitas, prefiks):
    npm = identitas.get("npm") or "NPM"
    nama = (identitas.get("nama") or "Mahasiswa").replace(" ", "_")
    return f"{prefiks}_{npm}_{nama}.pdf"
