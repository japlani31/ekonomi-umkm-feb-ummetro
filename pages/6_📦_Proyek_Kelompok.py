# -*- coding: utf-8 -*-
"""Proyek kelompok: identitas, unggah proposal, rubrik penilaian mandiri, PDF, dan setor data."""
import base64

import streamlit as st

import utils
from storage import kirim_nilai, kirim_file

utils.set_page("Proyek Kelompok", "📦")
identitas = utils.identitas_sidebar()
utils.pengaturan_sidebar()

st.markdown("## 📦 Proyek Pengembangan UMKM (Kelompok)")
st.caption("Komponen terbesar penilaian (30% dari RPS). Isi identitas proyek, unggah proposal, "
           "lalu nilai sendiri pekerjaan kelompok dengan rubrik resmi sebagai bahan refleksi.")

# Rubrik resmi: (kriteria, bobot persen)
RUBRIK = [
    ("Kelengkapan & kualitas proposal", 25),
    ("Pengumpulan data lapangan", 20),
    ("Kualitas analisis (SWOT/keuangan)", 20),
    ("Teknik penyajian / presentasi", 15),
    ("Kemampuan menanggapi pertanyaan", 10),
    ("Kualitas kesimpulan & rekomendasi", 10),
]

st.markdown("### 1. Identitas Proyek")
c1, c2 = st.columns(2)
kelompok = c1.text_input("Nama / nomor kelompok", placeholder="cth: Kelompok 3")
kelas = c2.text_input("Kelas / Semester", value=f"Semester {identitas.get('semester','2')}")
judul = st.text_input("Judul proyek", placeholder="cth: Strategi Digitalisasi Keripik Pisang Bu Sari")
umkm = st.text_input("UMKM yang dianalisis", placeholder="cth: Keripik Pisang Bu Sari, Metro")
anggota = st.text_area("Anggota kelompok (nama & NPM, satu per baris)", height=120,
                       placeholder="Aisyah Putri - 23110001\nBudi Santoso - 23110002")

st.markdown("### 2. Unggah Proposal")
berkas = st.file_uploader("Unggah file proposal (PDF/DOCX, maks 15 MB)",
                          type=["pdf", "docx"], accept_multiple_files=False)
if berkas and berkas.size > 15 * 1024 * 1024:
    st.error("Ukuran file melebihi 15 MB. Kompres dulu atau unggah versi PDF.")
    berkas = None

st.markdown("### 3. Penilaian Mandiri (Rubrik)")
st.caption("Geser tiap kriteria 0-100 sesuai kondisi pekerjaan kelompok. Bobot mengikuti rubrik dosen.")
skor_input = {}
for kriteria, bobot in RUBRIK:
    skor_input[kriteria] = st.slider(f"{kriteria}  ·  bobot {bobot}%", 0, 100, 75, step=5,
                                     key=f"rub_{kriteria}")

rubrik_rows = []
total = 0.0
for kriteria, bobot in RUBRIK:
    skor = skor_input[kriteria]
    terbobot = skor * bobot / 100
    total += terbobot
    rubrik_rows.append((kriteria, bobot, skor, terbobot))

st.markdown(f"""<div class="card" style="text-align:center">
<div style="font-size:.9rem;color:#6b6786">NILAI MANDIRI PROYEK</div>
<div style="font-size:2.6rem;font-weight:800;color:#4b2fd6;font-family:'Space Grotesk'">{total:.1f}</div>
<small>nilai akhir tetap ditentukan dosen</small></div>""", unsafe_allow_html=True)
catatan = st.text_area("Catatan / refleksi kelompok (opsional)", height=90)

st.divider()
info = {"kelompok": kelompok, "kelas": kelas, "judul": judul, "umkm": umkm, "anggota": anggota}
siap = bool(kelompok.strip() and judul.strip() and anggota.strip())

c3, c4 = st.columns(2)
with c3:
    if siap:
        pdf = utils.pdf_proyek(info, rubrik_rows, total, catatan)
        st.download_button("📥 Unduh lembar proyek + rubrik (PDF)", pdf,
                           file_name=f"Proyek_{kelompok.replace(' ','_') or 'Kelompok'}.pdf",
                           mime="application/pdf", width="stretch")
    else:
        st.button("📥 Unduh lembar proyek (PDF)", disabled=True, width="stretch")
        st.caption("Isi minimal nama kelompok, judul, dan anggota dulu.")

with c4:
    if st.button("✅ Setor proyek ke dosen", width="stretch", disabled=not siap):
        # 1) catat metadata + nilai mandiri
        idn = {"nama": kelompok, "npm": (anggota.splitlines()[0] if anggota.strip() else "-"),
               "semester": identitas.get("semester", "2"), "mk": identitas.get("mk", "Ekonomi UMKM"),
               "institusi": utils.INSTITUSI}
        sukses, pesan = kirim_nilai(idn, "Proyek Kelompok", total, 0, 0,
                                    detail={"judul": judul, "umkm": umkm, "anggota": anggota,
                                            "rubrik": {r[0]: r[2] for r in rubrik_rows}})
        if sukses:
            st.success("✅ " + pesan)
        else:
            st.warning("⚠️ " + pesan)
        # 2) unggah file (best-effort)
        if berkas is not None:
            b64 = base64.b64encode(berkas.getvalue()).decode()
            ok_f, pesan_f = kirim_file(berkas.name, b64, info)
            (st.success if ok_f else st.info)(("📎 " if ok_f else "📎 ") + pesan_f)
        else:
            st.info("Belum ada file proposal yang diunggah. Kamu bisa setor file menyusul.")

st.caption("Saran: lampirkan data lapangan (foto, wawancara, angka penjualan) di proposal "
           "agar analisis kuat dan rekomendasi tepat sasaran.")
