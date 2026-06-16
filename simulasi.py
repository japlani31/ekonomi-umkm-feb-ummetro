# -*- coding: utf-8 -*-
"""
Mesin simulasi interaktif Ekonomi UMKM.

Setiap pertemuan punya satu jenis simulasi (lihat field "sim" di content.py).
render(pid, identitas, kasus) menampilkan simulasi yang sesuai, mengisi angka
default dari studi kasus (bila dipilih), dan menyediakan unduh PDF berisi
identitas + ringkasan hasil. Grafik disembunyikan saat mode hemat data aktif.

Jenis: klasifikasi, freeform, bmc, labarugi, bep, harga, iklan, hpp, swot.
"""
import plotly.graph_objects as go
import streamlit as st

import utils
from content import get_pertemuan

WARNA = ["#6C4DF6", "#4cc9f0", "#f9844a", "#43aa8b", "#f94144"]


def rp(x):
    try:
        return "Rp" + f"{float(x):,.0f}".replace(",", ".")
    except Exception:
        return "Rp0"


def _d(kasus, key, fallback):
    """Ambil nilai default dari studi kasus bila ada, jika tidak pakai fallback."""
    if kasus and key in kasus:
        try:
            return type(fallback)(kasus[key])
        except Exception:
            return fallback
    return fallback


def _grafik(fig):
    """Tampilkan grafik kecuali mode hemat data aktif."""
    if utils.hemat_data():
        st.caption("Grafik disembunyikan (mode hemat data). Matikan di panel Aksesibilitas.")
    else:
        st.plotly_chart(fig, width="stretch")


# ----------------------------------------------------------------------------
def render(pid, identitas, kasus=None):
    p = get_pertemuan(pid)
    if not p:
        st.error("Pertemuan tidak ditemukan.")
        return
    if kasus:
        st.markdown(f"""<div class="ayat">🏪 <b>Studi kasus: {kasus['nama']}</b> · {kasus['kota']}
        · {kasus['sektor']}<br>{kasus['narasi']}</div>""", unsafe_allow_html=True)
        st.write("")
    peta = {
        "klasifikasi": sim_klasifikasi, "bmc": sim_bmc, "labarugi": sim_labarugi,
        "bep": sim_bep, "harga": sim_harga, "iklan": sim_iklan, "hpp": sim_hpp,
        "swot": sim_swot, "freeform": sim_freeform,
    }
    peta.get(p["sim"], sim_freeform)(p, identitas, kasus or {})


def _unduh(identitas, judul_sim, baris, catatan=""):
    pdf = utils.pdf_simulasi(identitas, judul_sim, baris, catatan)
    utils.tombol_unduh_pdf(pdf, utils.nama_file(identitas, "Simulasi"),
                           "📥 Simpan hasil simulasi ke PDF")


# ===== 1. KLASIFIKASI UMKM ==================================================
def sim_klasifikasi(p, identitas, kasus):
    st.markdown("#### 🧮 Kalkulator Klasifikasi UMKM")
    st.caption("Golongan usaha menurut PP No. 7 Tahun 2021 (modal usaha di luar tanah & bangunan, atau omzet tahunan).")
    c1, c2 = st.columns(2)
    modal = c1.number_input("Modal usaha (Rp)", min_value=0, value=_d(kasus, "modal", 800_000_000), step=50_000_000)
    omzet = c2.number_input("Omzet / penjualan tahunan (Rp)", min_value=0, value=_d(kasus, "omzet", 1_500_000_000), step=50_000_000)

    def kelas_modal(m):
        if m <= 1e9: return "Usaha Mikro"
        if m <= 5e9: return "Usaha Kecil"
        if m <= 10e9: return "Usaha Menengah"
        return "Di luar kriteria UMKM (Usaha Besar)"

    def kelas_omzet(o):
        if o <= 2e9: return "Usaha Mikro"
        if o <= 15e9: return "Usaha Kecil"
        if o <= 50e9: return "Usaha Menengah"
        return "Di luar kriteria UMKM (Usaha Besar)"

    km, ko = kelas_modal(modal), kelas_omzet(omzet)
    c1.success(f"Berdasarkan **modal**: {km}")
    c2.success(f"Berdasarkan **omzet**: {ko}")
    st.info(f"Kesimpulan: tergolong **{ko}** memakai dasar omzet, dan **{km}** memakai dasar modal. "
            "Pemerintah memakai dasar yang menguntungkan pelaku usaha.")
    baris = [("Modal usaha", rp(modal)), ("Omzet tahunan", rp(omzet)),
             ("Klasifikasi (modal)", km), ("Klasifikasi (omzet)", ko)]
    _unduh(identitas, "Simulasi Klasifikasi UMKM", baris,
           "Klasifikasi menentukan jenis bantuan, pajak, dan skema pembiayaan yang sesuai.")


# ===== 5. BUSINESS MODEL CANVAS =============================================
def sim_bmc(p, identitas, kasus):
    st.markdown("#### 🧩 Business Model Canvas UMKM")
    st.caption("Isi 9 blok kanvas untuk satu ide usaha. Singkat saja, poin-poin.")
    blok = [
        ("Segmen Pelanggan", "Siapa yang dilayani?"),
        ("Proposisi Nilai", "Masalah apa yang dipecahkan / nilai lebihnya?"),
        ("Saluran", "Bagaimana produk sampai ke pelanggan?"),
        ("Hubungan Pelanggan", "Cara menjaga & merawat pelanggan"),
        ("Arus Pendapatan", "Dari mana uang masuk?"),
        ("Sumber Daya Utama", "Aset/SDM/alat penting"),
        ("Aktivitas Utama", "Kegiatan inti usaha"),
        ("Mitra Utama", "Pemasok / rekan strategis"),
        ("Struktur Biaya", "Biaya terbesar usaha"),
    ]
    nilai = {}
    cols = st.columns(3)
    for i, (judul, ph) in enumerate(blok):
        nilai[judul] = cols[i % 3].text_area(judul, placeholder=ph, height=110, key=f"bmc_{i}")
    terisi = sum(1 for v in nilai.values() if v.strip())
    st.progress(terisi / 9, text=f"{terisi}/9 blok terisi")
    baris = [(k, v or "-") for k, v in nilai.items()]
    _unduh(identitas, "Business Model Canvas UMKM", baris,
           "BMC membantu melihat keseluruhan model usaha dalam satu halaman sebelum eksekusi.")


# ===== 6. LABA RUGI =========================================================
def sim_labarugi(p, identitas, kasus):
    st.markdown("#### 💰 Simulasi Laba Rugi Sederhana")
    st.caption("Catat pendapatan dan beban usaha bulanan. Aturan emas: pisahkan uang usaha dan pribadi.")
    pendapatan = st.number_input("Total pendapatan / penjualan bulan ini (Rp)",
                                 min_value=0, value=_d(kasus, "pendapatan", 15_000_000), step=500_000)
    st.markdown("**Beban usaha**")
    c1, c2, c3 = st.columns(3)
    bahan = c1.number_input("Bahan baku (Rp)", min_value=0, value=_d(kasus, "bahan", 6_000_000), step=250_000)
    gaji = c2.number_input("Gaji / upah (Rp)", min_value=0, value=_d(kasus, "gaji", 3_000_000), step=250_000)
    sewa = c3.number_input("Sewa & utilitas (Rp)", min_value=0, value=_d(kasus, "sewa", 1_500_000), step=250_000)
    c4, c5 = st.columns(2)
    promosi = c4.number_input("Promosi (Rp)", min_value=0, value=_d(kasus, "promosi", 800_000), step=100_000)
    lain = c5.number_input("Lain-lain (Rp)", min_value=0, value=_d(kasus, "lain", 500_000), step=100_000)

    total_beban = bahan + gaji + sewa + promosi + lain
    laba = pendapatan - total_beban
    margin = (laba / pendapatan * 100) if pendapatan else 0
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Beban", rp(total_beban))
    m2.metric("Laba / Rugi Bersih", rp(laba), delta=("Untung" if laba >= 0 else "Rugi"))
    m3.metric("Margin Laba", f"{margin:.1f}%")

    fig = go.Figure(go.Waterfall(
        orientation="v",
        measure=["absolute", "relative", "relative", "relative", "relative", "relative", "total"],
        x=["Pendapatan", "Bahan", "Gaji", "Sewa", "Promosi", "Lain", "Laba/Rugi"],
        y=[pendapatan, -bahan, -gaji, -sewa, -promosi, -lain, laba],
        connector={"line": {"color": "#c9c4e6"}}))
    fig.update_layout(height=360, margin=dict(t=20, b=10), showlegend=False)
    _grafik(fig)

    baris = [("Pendapatan", rp(pendapatan)), ("Bahan baku", rp(bahan)), ("Gaji/upah", rp(gaji)),
             ("Sewa & utilitas", rp(sewa)), ("Promosi", rp(promosi)), ("Lain-lain", rp(lain)),
             ("Total beban", rp(total_beban)), ("Laba/Rugi bersih", rp(laba)), ("Margin", f"{margin:.1f}%")]
    _unduh(identitas, "Simulasi Laba Rugi UMKM", baris,
           f"Usaha {'menghasilkan laba' if laba>=0 else 'mengalami kerugian'} bulan ini. "
           "Margin sehat UMKM umumnya di atas 15 persen.")


# ===== 7. BEP ===============================================================
def sim_bep(p, identitas, kasus):
    st.markdown("#### ⚖️ Kalkulator Break Even Point (BEP)")
    st.caption("BEP adalah titik usaha tidak untung dan tidak rugi. Berguna saat mengajukan pembiayaan/KUR.")
    c1, c2, c3 = st.columns(3)
    harga = c1.number_input("Harga jual per unit (Rp)", min_value=1, value=_d(kasus, "harga", 20_000), step=1_000)
    biaya_var = c2.number_input("Biaya variabel per unit (Rp)", min_value=0, value=_d(kasus, "biaya_var", 12_000), step=1_000)
    biaya_tetap = c3.number_input("Biaya tetap per bulan (Rp)", min_value=0, value=_d(kasus, "biaya_tetap", 4_000_000), step=250_000)

    margin_unit = harga - biaya_var
    if margin_unit <= 0:
        st.error("Harga jual harus lebih besar dari biaya variabel per unit. Perbaiki dulu.")
        return
    bep_unit = biaya_tetap / margin_unit
    bep_rupiah = bep_unit * harga
    m1, m2, m3 = st.columns(3)
    m1.metric("Margin kontribusi/unit", rp(margin_unit))
    m2.metric("BEP (unit)", f"{bep_unit:,.0f}".replace(",", ".") + " unit")
    m3.metric("BEP (rupiah)", rp(bep_rupiah))

    maks = int(bep_unit * 2) + 1
    qty = list(range(0, maks, max(1, maks // 40)))
    fig = go.Figure()
    fig.add_scatter(x=qty, y=[harga * q for q in qty], name="Pendapatan", line=dict(color="#43aa8b", width=3))
    fig.add_scatter(x=qty, y=[biaya_tetap + biaya_var * q for q in qty], name="Total biaya", line=dict(color="#f94144", width=3))
    fig.add_vline(x=bep_unit, line_dash="dash", line_color="#6C4DF6")
    fig.update_layout(height=360, margin=dict(t=20), xaxis_title="Jumlah unit", yaxis_title="Rupiah")
    _grafik(fig)

    baris = [("Harga jual/unit", rp(harga)), ("Biaya variabel/unit", rp(biaya_var)),
             ("Biaya tetap/bulan", rp(biaya_tetap)), ("Margin kontribusi/unit", rp(margin_unit)),
             ("BEP unit", f"{bep_unit:,.0f}".replace(",", ".")), ("BEP rupiah", rp(bep_rupiah))]
    _unduh(identitas, "Simulasi Break Even Point UMKM", baris,
           f"Usaha mulai untung setelah menjual lebih dari {bep_unit:,.0f} unit per bulan.".replace(",", "."))


# ===== 8. PENETAPAN HARGA ===================================================
def sim_harga(p, identitas, kasus):
    st.markdown("#### 🏷️ Simulasi Penetapan Harga")
    st.caption("Tetapkan harga jual dari biaya pokok + markup, lalu bandingkan dengan pesaing.")
    c1, c2 = st.columns(2)
    hpp = c1.number_input("Biaya pokok per unit / HPP (Rp)", min_value=0, value=_d(kasus, "hpp", 12_000), step=500)
    markup = c2.slider("Markup keuntungan (%)", 5, 200, _d(kasus, "markup", 40), step=5)
    harga_pesaing = st.number_input("Harga pesaing sejenis (Rp)", min_value=0, value=_d(kasus, "harga_pesaing", 20_000), step=500)

    harga_jual = hpp * (1 + markup / 100)
    laba_unit = harga_jual - hpp
    selisih = harga_jual - harga_pesaing
    m1, m2, m3 = st.columns(3)
    m1.metric("Harga jual usulan", rp(harga_jual))
    m2.metric("Laba per unit", rp(laba_unit))
    m3.metric("vs Pesaing", rp(abs(selisih)), delta=("Lebih mahal" if selisih > 0 else "Lebih murah"))

    if selisih > harga_pesaing * 0.15:
        st.warning("Harga cukup jauh di atas pesaing. Pastikan ada nilai lebih (kualitas, layanan, merek).")
    elif selisih < -harga_pesaing * 0.15:
        st.info("Harga di bawah pesaing menarik pembeli, tapi jaga jangan sampai margin terlalu tipis.")
    else:
        st.success("Harga kompetitif, sejajar dengan pasar.")
    baris = [("HPP/unit", rp(hpp)), ("Markup", f"{markup}%"), ("Harga jual usulan", rp(harga_jual)),
             ("Laba/unit", rp(laba_unit)), ("Harga pesaing", rp(harga_pesaing))]
    _unduh(identitas, "Simulasi Penetapan Harga UMKM", baris)


# ===== 9. IKLAN DIGITAL =====================================================
def sim_iklan(p, identitas, kasus):
    st.markdown("#### 📱 Simulasi Iklan Digital & ROAS")
    st.caption("Perkirakan hasil iklan media sosial: berapa penjualan dan apakah iklannya untung (ROAS).")
    c1, c2, c3 = st.columns(3)
    budget = c1.number_input("Anggaran iklan (Rp)", min_value=0, value=_d(kasus, "budget", 1_000_000), step=100_000)
    cpc = c2.number_input("Biaya per klik / CPC (Rp)", min_value=1, value=_d(kasus, "cpc", 1_000), step=100)
    konversi = c3.slider("Tingkat konversi (%)", 0.5, 20.0, float(_d(kasus, "konversi", 3.0)), step=0.5)
    aov = st.number_input("Rata-rata belanja per pembeli / AOV (Rp)", min_value=0, value=_d(kasus, "aov", 75_000), step=5_000)

    klik = budget / cpc if cpc else 0
    pembeli = klik * konversi / 100
    pendapatan = pembeli * aov
    roas = (pendapatan / budget) if budget else 0
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Perkiraan klik", f"{klik:,.0f}".replace(",", "."))
    m2.metric("Perkiraan pembeli", f"{pembeli:,.0f}".replace(",", "."))
    m3.metric("Perkiraan pendapatan", rp(pendapatan))
    m4.metric("ROAS", f"{roas:.2f}x", delta=("Untung" if roas >= 1 else "Rugi"))

    if roas >= 2:
        st.success("ROAS sehat. Iklan menghasilkan lebih dari 2x biayanya.")
    elif roas >= 1:
        st.info("Iklan balik modal tapi tipis. Perbaiki konten atau penargetan.")
    else:
        st.warning("Iklan masih rugi. Naikkan konversi/AOV atau turunkan CPC sebelum menambah anggaran.")
    baris = [("Anggaran iklan", rp(budget)), ("CPC", rp(cpc)), ("Konversi", f"{konversi}%"),
             ("AOV", rp(aov)), ("Perkiraan pembeli", f"{pembeli:,.0f}".replace(",", ".")),
             ("Perkiraan pendapatan", rp(pendapatan)), ("ROAS", f"{roas:.2f}x")]
    _unduh(identitas, "Simulasi Iklan Digital UMKM", baris)


# ===== 10. HPP ==============================================================
def sim_hpp(p, identitas, kasus):
    st.markdown("#### 🏭 Kalkulator Harga Pokok Produksi (HPP)")
    st.caption("Hitung biaya membuat satu unit produk: bahan baku + tenaga kerja + overhead.")
    c1, c2, c3 = st.columns(3)
    bahan = c1.number_input("Total biaya bahan baku (Rp)", min_value=0, value=_d(kasus, "bahan_total", 3_000_000), step=100_000)
    tk = c2.number_input("Total biaya tenaga kerja (Rp)", min_value=0, value=_d(kasus, "tk", 1_500_000), step=100_000)
    overhead = c3.number_input("Total overhead (Rp)", min_value=0, value=_d(kasus, "overhead", 900_000), step=100_000)
    unit = st.number_input("Jumlah unit yang diproduksi", min_value=1, value=_d(kasus, "unit", 500), step=10)

    total = bahan + tk + overhead
    hpp_unit = total / unit
    m1, m2 = st.columns(2)
    m1.metric("Total biaya produksi", rp(total))
    m2.metric("HPP per unit", rp(hpp_unit))

    fig = go.Figure(go.Pie(labels=["Bahan baku", "Tenaga kerja", "Overhead"],
                           values=[bahan, tk, overhead], hole=.5, marker=dict(colors=WARNA[:3])))
    fig.update_layout(height=320, margin=dict(t=10, b=10))
    _grafik(fig)
    baris = [("Bahan baku", rp(bahan)), ("Tenaga kerja", rp(tk)), ("Overhead", rp(overhead)),
             ("Total biaya produksi", rp(total)), ("Jumlah unit", f"{unit}"), ("HPP per unit", rp(hpp_unit))]
    _unduh(identitas, "Simulasi HPP UMKM", baris,
           "HPP per unit adalah dasar menentukan harga jual minimum agar tidak rugi.")


# ===== 14. SWOT =============================================================
def sim_swot(p, identitas, kasus):
    st.markdown("#### 🧭 Analisis SWOT UMKM")
    st.caption("Petakan kekuatan, kelemahan, peluang, dan ancaman usaha pilihanmu (poin-poin singkat).")
    c1, c2 = st.columns(2)
    s = c1.text_area("💪 Strength (Kekuatan)", height=130, key="sw_s")
    w = c2.text_area("🔧 Weakness (Kelemahan)", height=130, key="sw_w")
    o = c1.text_area("🚀 Opportunity (Peluang)", height=130, key="sw_o")
    t = c2.text_area("⚠️ Threat (Ancaman)", height=130, key="sw_t")
    strategi = st.text_area("Rekomendasi strategi (berdasar data & temuan lapangan)", height=110, key="sw_str")
    baris = [("Strength", s or "-"), ("Weakness", w or "-"),
             ("Opportunity", o or "-"), ("Threat", t or "-"), ("Strategi", strategi or "-")]
    _unduh(identitas, "Analisis SWOT UMKM", baris,
           "SWOT menjadi dasar menyusun rekomendasi pada proposal pengembangan UMKM.")


# ===== FREEFORM: lembar analisis terpandu ==================================
PROMPT_FREEFORM = {
    2: [("Nama UMKM yang diamati", "cth: Keripik Bu Sari"),
        ("Peran usaha ini bagi ekonomi sekitar", "lapangan kerja, pemasok lokal, dll"),
        ("Kontribusi yang paling terasa", "")],
    3: [("Nama UMKM yang diamati", ""),
        ("Tiga masalah utama yang dihadapi", "1... 2... 3..."),
        ("Akar penyebab masalah tersebut", ""),
        ("Usulan solusi awal", "")],
    4: [("Nama UMKM", ""),
        ("Status legalitas (NIB/PIRT/Halal/merek)", "sudah punya yang mana?"),
        ("Perizinan yang belum dimiliki", ""),
        ("Lembaga pendukung yang bisa dihubungi", "OJK, Dinas Koperasi, dll")],
    11: [("Nama UMKM", ""),
         ("Jumlah & susunan tenaga kerja", ""),
         ("Kebutuhan pelatihan / pengembangan", ""),
         ("Rencana peningkatan kapasitas SDM", "")],
    12: [("Produk saat ini", ""),
         ("Ide inovasi produk/kemasan/layanan", ""),
         ("Keunggulan dari inovasi tersebut", ""),
         ("Langkah uji coba (MVP)", "")],
    13: [("Nama UMKM", ""),
         ("Kesiapan digital saat ini", "punya akun marketplace? medsos?"),
         ("Peluang go global / ekspor", ""),
         ("Langkah transformasi digital berikutnya", "")],
}


def sim_freeform(p, identitas, kasus):
    st.markdown(f"#### 📝 Lembar Analisis: {p['judul']}")
    st.caption("Isi berdasarkan pengamatan terhadap UMKM nyata di sekitarmu. Jawaban bisa disimpan ke PDF.")
    prompts = PROMPT_FREEFORM.get(p["id"],
                                  [("Pokok pikiran utama", ""), ("Contoh nyata di lapangan", ""),
                                   ("Kesimpulan & rekomendasi", "")])
    nilai = {}
    for i, (label, ph) in enumerate(prompts):
        nilai[label] = st.text_area(label, placeholder=ph, height=110, key=f"ff_{p['id']}_{i}")
    terisi = sum(1 for v in nilai.values() if v.strip())
    st.progress(terisi / len(prompts), text=f"{terisi}/{len(prompts)} bagian terisi")
    baris = [(k, v or "-") for k, v in nilai.items()]
    _unduh(identitas, f"Lembar Analisis - {p['judul']}", baris)
