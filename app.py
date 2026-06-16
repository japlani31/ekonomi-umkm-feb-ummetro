# -*- coding: utf-8 -*-
"""
Beranda aplikasi pembelajaran Ekonomi UMKM.
Prodi S1 Manajemen - FEB Universitas Muhammadiyah Metro.
Dosen: Ardiansyah Japlani, S.E., M.B.A.

Jalankan:  streamlit run app.py
"""
import streamlit as st

import utils
from content import PERTEMUAN, PROF, CPMK

utils.set_page("Beranda", "🏪")
utils.identitas_sidebar()
utils.pengaturan_sidebar()

st.markdown("""
<div class="hero">
  <span class="chip">FEB · UM Metro</span>
  <span class="chip">S1 Manajemen · Semester 2</span>
  <span class="chip">3 SKS</span>
  <h1>Ekonomi UMKM</h1>
  <p>Belajar membangun usaha mikro, kecil, dan menengah dari nol: dari konsep,
  keuangan, pemasaran digital, sampai bikin proposal pengembangan. Materi lengkap,
  simulasi yang bisa kamu utak-atik, dan kuis tiap pertemuan. Yuk mulai.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
c1, c2, c3, c4 = st.columns(4)
for col, ic, ang, ket in [
    (c1, "📚", "14", "Pertemuan materi"),
    (c2, "🧪", "9", "Jenis simulasi"),
    (c3, "📝", "20", "Soal Tugas"),
    (c4, "🎓", "1", "UAS terjadwal"),
]:
    col.markdown(f"""<div class="card" style="text-align:center">
    <div class="ic">{ic}</div>
    <div style="font-size:1.8rem;font-weight:800;font-family:'Space Grotesk';color:#4b2fd6">{ang}</div>
    <small>{ket}</small></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("### Cara pakai aplikasi ini")
g1, g2, g3 = st.columns(3)
g1.markdown("""<div class="card"><div class="ic">1️⃣</div>
<h4>Baca & pahami</h4><small>Buka <b>Materi & Kuis</b>, baca tiap pertemuan,
unduh PDF-nya, lalu uji paham lewat kuis singkat.</small></div>""", unsafe_allow_html=True)
g2.markdown("""<div class="card"><div class="ic">2️⃣</div>
<h4>Coba simulasinya</h4><small>Masuk <b>Simulasi Interaktif</b>, hitung BEP, laba rugi,
HPP, ROAS iklan, sampai SWOT. Hasilnya bisa disimpan ke PDF.</small></div>""", unsafe_allow_html=True)
g3.markdown("""<div class="card"><div class="ic">3️⃣</div>
<h4>Kerjakan tugas</h4><small>Selesaikan <b>Tugas</b> 20 soal (15 menit) dan <b>UAS</b>.
Nilai langsung muncul dan otomatis tercatat untuk dosen.</small></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("### Empat capaian utama (CPMK)")
cc = st.columns(4)
ikon_cpmk = {1: "🏪", 2: "🏛️", 3: "📊", 4: "🚀"}
for i, (no, teks) in enumerate(CPMK.items()):
    cc[i].markdown(f"""<div class="card"><span class="pill pill-cpmk">CPMK {no}</span>
    <div class="ic" style="margin-top:.4rem">{ikon_cpmk[no]}</div>
    <small>{teks}</small></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("### Nilai profetik yang ditanam")
pc = st.columns(4)
for i, (key, v) in enumerate(PROF.items()):
    pc[i].markdown(f"""<div class="card"><div class="ic">{v['ic']}</div>
    <h4>{v['nm']}</h4><small>{v['desc']}</small></div>""", unsafe_allow_html=True)

st.write("")
with st.expander("📊 Bobot penilaian (sesuai RPS)"):
    st.markdown("""
| Komponen | Bobot |
|---|---|
| Aktivitas Partisipatif | 20% |
| Hasil Proyek | 30% |
| Kuis | 5% |
| Tugas | 5% |
| UTS | 15% |
| UAS | 25% |

Kuis 1 di Pertemuan 4, Kuis 2 di Pertemuan 11. Tugas 1 di Pertemuan 5, Tugas 2 di Pertemuan 12.
UTS pada Pertemuan 8, UAS pada Pertemuan 16.
""")

st.caption("Gunakan menu di panel kiri untuk berpindah halaman. Selamat belajar, "
           "dan ingat: membangun UMKM berarti ikut membangun bangsa.")
