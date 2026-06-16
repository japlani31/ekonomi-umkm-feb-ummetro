# -*- coding: utf-8 -*-
"""
Mesin ujian pilihan ganda untuk Tugas dan UAS.

Fitur penegak kejujuran (sejauh yang bisa dilakukan aplikasi web):
- Wajib isi Nama & NPM sebelum mulai.
- Soal dan urutan opsi diacak per mahasiswa (seed dari NPM), jadi sukar discontek.
- Hitung mundur waktu. Tidak ada perpanjangan. Habis waktu = otomatis dikumpulkan.
- Salin teks, klik kanan, dan paste dinonaktifkan selama ujian agar soal tidak
  mudah ditempel ke chatbot AI.
- Hanya satu kali pengerjaan per sesi. Saat klik "Selesai", nilai langsung muncul
  dan otomatis terkirim ke data dosen.

Catatan jujur untuk dosen: tidak ada aplikasi web yang 100 persen anti-AI. Langkah di
atas adalah penghalang praktis yang kuat. Pengawasan tetap melengkapi, bukan diganti.
"""
import hashlib
import random
import time

import streamlit as st
import streamlit.components.v1 as components

import utils
from storage import kirim_nilai


def _anti_contek_js():
    # Penghalang salin-tempel via JS. Dibungkus try agar app tetap jalan walau
    # API komponen berubah di versi Streamlit mendatang. CSS .lock-copy tetap
    # menonaktifkan seleksi teks sebagai lapisan kedua.
    try:
        components.html("""
        <script>
        const doc = window.parent.document;
        doc.addEventListener('contextmenu', e => e.preventDefault());
        doc.addEventListener('copy',  e => e.preventDefault());
        doc.addEventListener('cut',   e => e.preventDefault());
        doc.addEventListener('paste', e => e.preventDefault());
        doc.body.style.webkitUserSelect = 'none';
        doc.body.style.userSelect = 'none';
        </script>
        """, height=0)
    except Exception:
        pass


def _acak(soal, npm, kegiatan, ambil=None):
    """Pilih subset soal (bila ambil diisi) lalu acak urutan & opsi, stabil per NPM."""
    seed = int(hashlib.md5(f"{npm}-{kegiatan}".encode()).hexdigest(), 16) % (2**32)
    rng = random.Random(seed)
    indeks = list(range(len(soal)))
    if ambil and 0 < ambil < len(soal):
        urut = rng.sample(indeks, ambil)
    else:
        urut = indeks[:]
    rng.shuffle(urut)
    opsi_urut = {}
    for qi in urut:
        idx = list(range(len(soal[qi]["o"])))
        rng.shuffle(idx)
        opsi_urut[qi] = idx
    return urut, opsi_urut


def _grade(soal, urut, opsi_urut, jawaban):
    benar = 0
    rincian = []
    for qi in urut:
        s = soal[qi]
        dipilih = jawaban.get(qi)  # teks opsi yang dipilih
        teks_benar = s["o"][s["a"]]
        ok = (dipilih == teks_benar)
        if ok:
            benar += 1
        rincian.append({"q": s["q"], "jawab": dipilih or "(tidak dijawab)",
                        "kunci": teks_benar, "benar": ok})
    total = len(urut)  # jumlah soal yang benar-benar diberikan ke mahasiswa
    skor = (benar / total * 100) if total else 0
    return skor, benar, total, rincian


def jalankan(kegiatan, judul, soal, durasi_menit, identitas, ambil=None):
    """kegiatan: kode unik mis. 'tugas' / 'uas'. soal: list {q,o,a}.
    ambil: bila diisi, tiap mahasiswa hanya menerima sejumlah itu soal acak dari pool."""
    k = kegiatan
    ss = st.session_state
    ss.setdefault(f"{k}_mulai", False)
    ss.setdefault(f"{k}_selesai", False)
    ss.setdefault(f"{k}_hasil", None)

    if not soal:
        st.info("Soal untuk bagian ini belum dibuka oleh dosen. Silakan cek kembali nanti.")
        return

    # ---------- Layar hasil ----------
    if ss[f"{k}_selesai"] and ss[f"{k}_hasil"]:
        _layar_hasil(k, judul, identitas, ss[f"{k}_hasil"])
        return

    # ---------- Layar mulai ----------
    if not ss[f"{k}_mulai"]:
        st.markdown(f"### {judul}")
        st.markdown(f"""
<div class="card">
<b>Aturan pengerjaan</b>
<ul>
<li>Jumlah soal: <b>{ambil or len(soal)}</b> pilihan ganda (diambil acak dari bank soal).</li>
<li>Waktu: <b>{durasi_menit} menit</b>. Tidak ada perpanjangan waktu.</li>
<li>Begitu waktu habis, jawaban otomatis dikumpulkan apa adanya.</li>
<li>Soal dan pilihan jawaban diacak. Salin-tempel dinonaktifkan.</li>
<li>Hanya satu kali pengerjaan. Kerjakan jujur dan mandiri tanpa bantuan AI.</li>
</ul>
</div>
""", unsafe_allow_html=True)
        if not utils.identitas_lengkap():
            st.warning("Isi **Nama** dan **NPM** di panel kiri dulu sebelum memulai.")
            return
        st.write("")
        if st.button(f"🚀 Mulai {judul}", width='stretch'):
            ss[f"{k}_mulai"] = True
            ss[f"{k}_start_ts"] = time.time()
            urut, opsi_urut = _acak(soal, identitas["npm"], k, ambil)
            ss[f"{k}_urut"] = urut
            ss[f"{k}_opsi"] = opsi_urut
            st.rerun()
        return

    # ---------- Layar pengerjaan ----------
    _anti_contek_js()
    durasi_detik = durasi_menit * 60
    sisa = int(durasi_detik - (time.time() - ss[f"{k}_start_ts"]))

    if sisa <= 0:
        _kumpulkan(k, judul, soal, identitas)
        st.rerun()

    @st.fragment(run_every=1)
    def _timer():
        sisa_kini = int(durasi_detik - (time.time() - ss[f"{k}_start_ts"]))
        if sisa_kini <= 0:
            ss[f"{k}_paksa"] = True
            st.rerun()
        m, d = divmod(max(sisa_kini, 0), 60)
        kelas = "timer-warn" if sisa_kini <= 60 else "timer-ok"
        st.markdown(f'<div class="{kelas}">⏳ Sisa waktu {m:02d}:{d:02d}</div>',
                    unsafe_allow_html=True)

    if ss.get(f"{k}_paksa"):
        _kumpulkan(k, judul, soal, identitas)
        st.rerun()

    _timer()
    st.markdown(f"### {judul}")
    st.caption("Pilih satu jawaban tiap nomor. Klik **Selesai** bila sudah yakin.")

    urut = ss[f"{k}_urut"]
    opsi_urut = ss[f"{k}_opsi"]
    jawaban = {}
    st.markdown('<div class="lock-copy">', unsafe_allow_html=True)
    for no, qi in enumerate(urut, 1):
        s = soal[qi]
        opsi_tampil = [s["o"][j] for j in opsi_urut[qi]]
        pilih = st.radio(f"**{no}. {s['q']}**", opsi_tampil, index=None, key=f"{k}_jwb_{qi}")
        jawaban[qi] = pilih
        st.divider()
    st.markdown('</div>', unsafe_allow_html=True)

    belum = sum(1 for qi in urut if jawaban.get(qi) is None)
    if belum:
        st.caption(f"Masih ada {belum} soal belum dijawab. Soal kosong dihitung salah.")
    if st.button("✅ Selesai & Kumpulkan", width='stretch'):
        ss[f"{k}_jawaban_final"] = jawaban
        _kumpulkan(k, judul, soal, identitas)
        st.rerun()


def _kumpulkan(k, judul, soal, identitas):
    ss = st.session_state
    jawaban = ss.get(f"{k}_jawaban_final", {})
    # Ambil jawaban terakhir dari widget bila ada
    for qi in ss.get(f"{k}_urut", []):
        v = ss.get(f"{k}_jwb_{qi}")
        if v is not None:
            jawaban[qi] = v
    skor, benar, total, rincian = _grade(soal, ss[f"{k}_urut"], ss[f"{k}_opsi"], jawaban)
    sukses, pesan = kirim_nilai(identitas, judul, skor, benar, total,
                                detail=[{"q": r["q"], "benar": r["benar"]} for r in rincian])
    ss[f"{k}_hasil"] = {"skor": skor, "benar": benar, "total": total,
                        "rincian": rincian, "sukses": sukses, "pesan": pesan}
    ss[f"{k}_selesai"] = True
    ss[f"{k}_mulai"] = False


def _layar_hasil(k, judul, identitas, hasil):
    skor = hasil["skor"]
    st.markdown(f"### Hasil {judul}")
    warna = "#067a4b" if skor >= 60 else "#c01b1b"
    st.markdown(f"""
<div class="card" style="text-align:center">
  <div style="font-size:.9rem;color:#6b6786">NILAI KAMU</div>
  <div style="font-size:3.2rem;font-weight:800;color:{warna};font-family:'Space Grotesk'">{skor:.0f}</div>
  <div style="color:#3a3358">{hasil['benar']} dari {hasil['total']} soal benar</div>
</div>
""", unsafe_allow_html=True)

    if hasil["sukses"]:
        st.success("✅ " + hasil["pesan"])
    else:
        st.warning("⚠️ " + hasil["pesan"])

    pdf = utils.pdf_nilai(identitas, judul, skor, hasil["benar"], hasil["total"], hasil["rincian"])
    utils.tombol_unduh_pdf(pdf, utils.nama_file(identitas, judul.replace(" ", "_")),
                           "📥 Unduh Bukti Nilai (PDF)")

    with st.expander("Lihat rincian jawaban"):
        for i, r in enumerate(hasil["rincian"], 1):
            tanda = "✅" if r["benar"] else "❌"
            st.markdown(f"{tanda} **{i}. {r['q']}**")
            st.caption(f"Jawabanmu: {r['jawab']}  ·  Kunci: {r['kunci']}")

    st.info("Ujian hanya dapat dikerjakan satu kali. Pekerjaanmu sudah tercatat.")
