# -*- coding: utf-8 -*-
"""Halaman RPS ringkas, info mata kuliah, dan dashboard rekap nilai untuk dosen."""
import json

import pandas as pd
import plotly.express as px
import streamlit as st

import utils
from storage import baca_cadangan, ambil_rekap

utils.set_page("RPS & Tentang", "📖")
utils.identitas_sidebar()
utils.pengaturan_sidebar()

st.markdown("## 📖 RPS & Tentang Mata Kuliah")

st.markdown("""
<div class="card">
<h4>Ekonomi UMKM · FEB 22012</h4>
<small>Mata Kuliah Wajib · 3 SKS (T=3, P=0) · Semester Genap 2025/2026<br>
Program Studi S1 Manajemen, Fakultas Ekonomi dan Bisnis,
Universitas Muhammadiyah Metro<br>
Dosen Pengampu: <b>Ardiansyah Japlani, S.E., M.B.A.</b><br>
Mata kuliah syarat: Pengantar Ekonomi / Pengantar Bisnis</small>
</div>
""", unsafe_allow_html=True)

st.write("")
st.markdown("### Deskripsi Singkat")
st.markdown(
    "Mata kuliah ini membekali mahasiswa Manajemen dengan pemahaman komprehensif "
    "tentang Usaha Mikro, Kecil, dan Menengah dari perspektif ekonomi dan manajemen: "
    "konsep dasar, kebijakan, ekosistem, pengelolaan keuangan, pemasaran, produksi, "
    "SDM, inovasi, dan digitalisasi, hingga merancang strategi pengembangan berbasis riset.")

st.markdown("### Rencana Perkuliahan Mingguan")
jadwal = pd.DataFrame([
    [1, "Konsep, Definisi & Klasifikasi UMKM", "Sub-CPMK 1", ""],
    [2, "Peran & Kontribusi UMKM", "Sub-CPMK 2", ""],
    [3, "Karakteristik & Permasalahan UMKM", "Sub-CPMK 3", ""],
    [4, "Regulasi, Kebijakan & Ekosistem UMKM", "Sub-CPMK 4", "Kuis 1"],
    [5, "Model Bisnis & Kewirausahaan", "Sub-CPMK 5", "Tugas 1"],
    [6, "Manajemen Keuangan Sederhana", "Sub-CPMK 6", ""],
    [7, "Perencanaan Keuangan & Akses Pembiayaan", "Sub-CPMK 7", ""],
    [8, "Ujian Tengah Semester (UTS)", "Evaluasi", "UTS"],
    [9, "Strategi Pemasaran Konvensional", "Sub-CPMK 8", ""],
    [10, "Pemasaran Digital & E-Commerce", "Sub-CPMK 9", ""],
    [11, "Manajemen Produksi & Operasi", "Sub-CPMK 10", "Kuis 2"],
    [12, "Manajemen SDM & Kapasitas Pelaku", "Sub-CPMK 11", "Tugas 2"],
    [13, "Inovasi Produk & Pengembangan", "Sub-CPMK 12", ""],
    [14, "Digitalisasi & UMKM Go Global", "Sub-CPMK 13", ""],
    [15, "Proposal Pengembangan UMKM Berbasis Riset", "Sub-CPMK 14", "Presentasi"],
    [16, "Ujian Akhir Semester (UAS)", "Evaluasi", "UAS"],
], columns=["Mg", "Topik", "Tahapan", "Evaluasi"])
st.dataframe(jadwal, hide_index=True, width="stretch")

with st.expander("📊 Bobot & kriteria penilaian"):
    st.markdown("""
**Bobot:** Aktivitas Partisipatif 20% · Hasil Proyek 30% · Kuis 5% · Tugas 5% · UTS 15% · UAS 25%

**Pustaka utama:** Tambunan (2020) *UMKM di Indonesia*; Saiman (2021) *Kewirausahaan*;
Kuncoro (2018) *Usaha Kecil dan Menengah di Indonesia*; BPS; SPADA UM Metro.
""")

st.divider()
st.markdown("### 🔐 Dashboard Dosen")
st.caption("Khusus dosen. Masukkan PIN untuk melihat rekap dan analisis nilai mahasiswa.")

with st.expander("Buka dashboard dosen"):
    pin = st.text_input("PIN dosen", type="password")
    try:
        pin_benar = st.secrets.get("DOSEN_PIN", "")
    except Exception:
        pin_benar = ""
    if not pin:
        st.caption("Masukkan PIN untuk melanjutkan.")
    elif pin != (pin_benar or "umkm2026"):
        st.error("PIN salah.")
    else:
        # Sumber data: utamakan Google Sheet, jatuh ke cadangan lokal
        df = None
        data, pesan = ambil_rekap(pin)
        if data:
            df = pd.DataFrame(data)
            st.success(f"Menampilkan {len(df)} catatan dari Google Sheet.")
        else:
            lokal = baca_cadangan()
            if lokal:
                df = pd.DataFrame(lokal)
                st.info(f"Sheet tidak terbaca ({pesan}). Menampilkan {len(df)} catatan cadangan lokal.")
            else:
                st.warning("Belum ada data nilai. Pastikan Apps Script sudah terhubung "
                           "atau ada mahasiswa yang sudah mengerjakan.")

        if df is not None and not df.empty:
            for kol in ["skor", "benar", "total"]:
                if kol in df.columns:
                    df[kol] = pd.to_numeric(df[kol], errors="coerce")

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Total catatan", len(df))
            if "npm" in df.columns:
                m2.metric("Mahasiswa unik", df["npm"].nunique())
            if "skor" in df.columns:
                m3.metric("Rata-rata nilai", f"{df['skor'].mean():.1f}")
                m4.metric("Nilai < 60", int((df["skor"] < 60).sum()))

            # Rata-rata per kegiatan
            if {"kegiatan", "skor"}.issubset(df.columns):
                rata = df.groupby("kegiatan")["skor"].mean().reset_index()
                fig1 = px.bar(rata, x="kegiatan", y="skor", title="Rata-rata nilai per kegiatan",
                              color="skor", color_continuous_scale="Purples", range_y=[0, 100])
                fig1.update_layout(height=320, margin=dict(t=40))
                st.plotly_chart(fig1, width="stretch")

                # Sebaran nilai
                fig2 = px.histogram(df, x="skor", nbins=10, title="Sebaran nilai",
                                    color_discrete_sequence=["#6C4DF6"])
                fig2.update_layout(height=300, margin=dict(t=40))
                st.plotly_chart(fig2, width="stretch")

            # Soal tersulit (parsing kolom detail Tugas/UAS)
            salah, muncul = {}, {}
            for _, row in df.iterrows():
                if str(row.get("kegiatan", "")).lower().startswith("proyek"):
                    continue
                try:
                    items = json.loads(row.get("detail", "") or "[]")
                except Exception:
                    items = []
                for it in items:
                    if not isinstance(it, dict) or "q" not in it:
                        continue
                    q = it["q"]
                    muncul[q] = muncul.get(q, 0) + 1
                    if not it.get("benar", True):
                        salah[q] = salah.get(q, 0) + 1
            if muncul:
                rows = [{"Soal": q, "% Salah": round(salah.get(q, 0) / muncul[q] * 100, 1),
                         "Muncul": muncul[q]} for q in muncul]
                sulit = pd.DataFrame(rows).sort_values("% Salah", ascending=False).head(10)
                st.markdown("**10 soal tersulit (paling sering salah)**")
                st.dataframe(sulit, hide_index=True, width="stretch")

            st.markdown("**Data lengkap**")
            st.dataframe(df, width="stretch")
            st.download_button("📥 Unduh rekap (CSV)", df.to_csv(index=False).encode("utf-8"),
                               file_name="rekap_nilai_umkm.csv", mime="text/csv")

st.caption("Aplikasi pembelajaran Ekonomi UMKM · dibuat untuk mahasiswa FEB UM Metro.")
