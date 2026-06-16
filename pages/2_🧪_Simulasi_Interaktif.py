# -*- coding: utf-8 -*-
"""Halaman simulasi interaktif tiap pertemuan + studi kasus lokal + unduh PDF."""
import streamlit as st

import utils
import simulasi
import studi_kasus
from content import PERTEMUAN, get_pertemuan

utils.set_page("Simulasi Interaktif", "🧪")
identitas = utils.identitas_sidebar()
utils.pengaturan_sidebar()

st.markdown("## 🧪 Simulasi Interaktif")
st.caption("Praktikkan materi lewat kalkulator dan lembar kerja. Isi angkanya, lihat hasilnya, "
           "lalu simpan ke PDF berisi identitasmu.")

JENIS = {
    "klasifikasi": "Kalkulator Klasifikasi UMKM", "bmc": "Business Model Canvas",
    "labarugi": "Laba Rugi Sederhana", "bep": "Break Even Point",
    "harga": "Penetapan Harga", "iklan": "Iklan Digital & ROAS",
    "hpp": "Harga Pokok Produksi", "swot": "Analisis SWOT",
    "freeform": "Lembar Analisis Terpandu",
}
NUMERIK = {"klasifikasi", "labarugi", "bep", "harga", "iklan", "hpp"}

col_a, col_b = st.columns([3, 2])
opsi = {f"Pertemuan {p['id']} · {p['judul']}  →  {JENIS.get(p['sim'],'')}": p["id"] for p in PERTEMUAN}
pilih = col_a.selectbox("Pilih simulasi", list(opsi.keys()))
pid = opsi[pilih]
p = get_pertemuan(pid)

kasus = {}
if p["sim"] in NUMERIK:
    daftar = studi_kasus.daftar()
    pil_kasus = col_b.selectbox("Isi angka dari studi kasus (opsional)",
                                ["— Tanpa studi kasus —"] + list(daftar.keys()))
    if pil_kasus in daftar:
        kasus = daftar[pil_kasus]
        st.caption("Angka di bawah otomatis terisi dari studi kasus. Kamu tetap bebas mengubahnya.")
else:
    col_b.caption("Studi kasus angka tersedia untuk simulasi hitung (BEP, laba rugi, HPP, dll).")

if not utils.identitas_lengkap():
    st.warning("Isi **Nama** dan **NPM** di panel kiri agar PDF hasil simulasi memuat identitasmu.")

st.divider()
simulasi.render(pid, identitas, kasus)

st.divider()
st.caption("Tip: ubah-ubah angkanya untuk melihat bagaimana keputusan memengaruhi hasil usaha.")
