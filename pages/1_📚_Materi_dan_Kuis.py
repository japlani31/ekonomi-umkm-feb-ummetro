# -*- coding: utf-8 -*-
"""Halaman materi bacaan lengkap + kuis singkat tiap pertemuan."""
import streamlit as st

import utils
from content import PERTEMUAN, PROF, CPMK, get_pertemuan

utils.set_page("Materi & Kuis", "📚")
identitas = utils.identitas_sidebar()
utils.pengaturan_sidebar()

st.markdown("## 📚 Materi & Kuis")
st.caption("Pilih pertemuan, baca materinya, unduh, lalu uji pemahaman lewat kuis singkat. "
           "Kuis di sini bersifat latihan dan tidak dinilai.")

opsi = {f"Pertemuan {p['id']} · {p['judul']}": p["id"] for p in PERTEMUAN}
pilih = st.selectbox("Pilih pertemuan", list(opsi.keys()))
p = get_pertemuan(opsi[pilih])

prof = PROF[p["prof"]]
st.markdown(f"""
<span class="pill pill-cpmk">CPMK {p['cpmk']}</span>
<span class="pill pill-prof">{prof['ic']} {prof['nm']}</span>
""", unsafe_allow_html=True)
st.markdown(f"### {p['judul']}")
st.caption(p["sub"])

if p.get("ayat_text"):
    st.markdown(f"""<div class="ayat">📖 <b>{p.get('ayat','')}</b><br>{p['ayat_text']}</div>""",
                unsafe_allow_html=True)
st.write("")

# Tampilkan materi dalam kotak yang nyaman dibaca
st.markdown('<div class="materi-box">', unsafe_allow_html=True)
st.markdown(p["baca"])
st.markdown('</div>', unsafe_allow_html=True)

st.write("")
col1, col2 = st.columns(2)
with col1:
    pdf = utils.pdf_materi(p["judul"], p["baca"], p["sub"])
    utils.tombol_unduh_pdf(pdf, f"Materi_P{p['id']}_{p['judul'].split()[0]}.pdf",
                           "📥 Unduh materi (PDF)")
with col2:
    md = f"# {p['judul']}\n\n_{p['sub']}_\n\n{p['baca']}"
    st.download_button("📄 Unduh materi (Markdown)", md.encode("utf-8"),
                       file_name=f"Materi_P{p['id']}.md", mime="text/markdown",
                       width='stretch')

st.divider()
st.markdown(f"### ✏️ Kuis Singkat · Pertemuan {p['id']}")
kuis = p.get("kuis", [])
if not kuis:
    st.info("Belum ada kuis untuk pertemuan ini.")
else:
    with st.form(f"kuis_{p['id']}"):
        jawab = []
        for i, s in enumerate(kuis, 1):
            pil = st.radio(f"**{i}. {s['q']}**", s["o"], index=None, key=f"k_{p['id']}_{i}")
            jawab.append(pil)
            st.write("")
        kirim = st.form_submit_button("Periksa jawaban", width='stretch')
    if kirim:
        benar = sum(1 for i, s in enumerate(kuis) if jawab[i] == s["o"][s["a"]])
        total = len(kuis)
        skor = benar / total * 100
        if skor == 100:
            st.success(f"Mantap! Semua benar ({benar}/{total}). Kamu paham betul materi ini.")
        elif skor >= 60:
            st.info(f"Bagus, {benar}/{total} benar ({skor:.0f}). Sedikit lagi sempurna.")
        else:
            st.warning(f"{benar}/{total} benar ({skor:.0f}). Baca ulang materinya ya, kamu pasti bisa.")
        with st.expander("Lihat kunci & pembahasan"):
            for i, s in enumerate(kuis, 1):
                tepat = jawab[i-1] == s["o"][s["a"]]
                st.markdown(f"{'✅' if tepat else '❌'} **{i}. {s['q']}**")
                st.caption(f"Jawaban benar: {s['o'][s['a']]}")

st.divider()
st.caption(f"Lanjut ke **Simulasi Interaktif** untuk mempraktikkan materi pertemuan {p['id']}.")
