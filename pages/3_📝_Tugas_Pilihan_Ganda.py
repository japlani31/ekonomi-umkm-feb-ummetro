# -*- coding: utf-8 -*-
"""Halaman Tugas: pilihan ganda DINILAI, dibuat per pertemuan.

Tiap pertemuan punya bank soal sendiri (field 'tugas' di content.py). Mahasiswa
memilih pertemuan, lalu mengerjakan paket soal acak khusus pertemuan itu:
15 menit, sekali kerjakan, auto-nilai, dan langsung tercatat untuk dosen.
"""
import streamlit as st

import utils
import ujian
from content import PERTEMUAN, get_pertemuan, DURASI_TUGAS_MENIT, JUMLAH_TUGAS_PER_PERTEMUAN

utils.set_page("Tugas", "📝")
identitas = utils.identitas_sidebar(wajib=True)
utils.pengaturan_sidebar()

st.markdown("## 📝 Tugas Pilihan Ganda (per Pertemuan)")
st.caption("Pilih pertemuan, lalu kerjakan tugasnya. Tiap mahasiswa mendapat paket soal acak. "
           "Kerjakan mandiri tanpa bantuan AI. Nilai otomatis tercatat untuk dosen.")

# Hanya pertemuan yang punya bank soal tugas
opsi = {f"Pertemuan {p['id']} · {p['judul']}": p["id"]
        for p in PERTEMUAN if p.get("tugas")}

# Kunci pilihan tersimpan agar tidak mereset ujian yang sedang berjalan
pilih = st.selectbox("Pilih pertemuan", list(opsi.keys()), key="tugas_pilih_pertemuan")
pid = opsi[pilih]
p = get_pertemuan(pid)
soal = p.get("tugas", [])

st.divider()
ujian.jalankan(
    kegiatan=f"tugas_p{pid}",
    judul=f"Tugas Pertemuan {pid}: {p['judul']}",
    soal=soal,
    durasi_menit=DURASI_TUGAS_MENIT,
    identitas=identitas,
    ambil=JUMLAH_TUGAS_PER_PERTEMUAN,
)
