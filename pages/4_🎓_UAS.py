# -*- coding: utf-8 -*-
"""Halaman UAS: soal diisi dosen di bank_soal.py (UAS). Sekali kerjakan, auto-nilai."""
import streamlit as st

import utils
import ujian
from bank_soal import UAS, DURASI_UAS_MENIT, JUMLAH_UAS

utils.set_page("UAS", "🎓")
identitas = utils.identitas_sidebar(wajib=True)
utils.pengaturan_sidebar()

st.markdown("## 🎓 Ujian Akhir Semester")
st.caption("Evaluasi penguasaan materi satu semester. Kerjakan jujur dan mandiri.")

if not UAS:
    st.info("📌 Soal UAS belum dibuka. Dosen akan mengisi soal pada waktunya. "
            "Pantau pengumuman di kelas atau SPADA.")
else:
    ujian.jalankan("uas", "Ujian Akhir Semester", UAS, DURASI_UAS_MENIT,
                   identitas, ambil=JUMLAH_UAS)
