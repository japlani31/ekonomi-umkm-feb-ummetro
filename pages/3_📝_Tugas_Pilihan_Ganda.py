# -*- coding: utf-8 -*-
"""Halaman Tugas: 20 soal acak dari bank 60+, 15 menit, sekali kerjakan, auto-nilai."""
import streamlit as st

import utils
import ujian
from bank_soal import TUGAS, DURASI_TUGAS_MENIT, JUMLAH_TUGAS

utils.set_page("Tugas", "📝")
identitas = utils.identitas_sidebar(wajib=True)
utils.pengaturan_sidebar()

st.markdown("## 📝 Tugas Pilihan Ganda")
st.caption("Tugas perorangan. Tiap mahasiswa mendapat paket soal acak. "
           "Kerjakan mandiri tanpa bantuan AI. Nilai otomatis tercatat untuk dosen.")

ujian.jalankan("tugas", "Tugas Pilihan Ganda", TUGAS, DURASI_TUGAS_MENIT,
               identitas, ambil=JUMLAH_TUGAS)
