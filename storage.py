# -*- coding: utf-8 -*-
"""
Pengiriman nilai ke Google Sheet milik dosen lewat Google Apps Script.

Alur:
  Streamlit  --(POST JSON)-->  Apps Script Web App  -->  Google Sheet di Drive dosen.

URL Apps Script disimpan di st.secrets["APPS_SCRIPT_URL"].
Lihat PANDUAN.md untuk cara membuat dan menempel URL-nya.
Jika URL belum diisi atau koneksi gagal, nilai dicatat ke file CSV lokal
sebagai cadangan supaya tidak ada data yang hilang.
"""
import csv
import json
import os
from datetime import datetime

import streamlit as st

try:
    import requests
except Exception:  # requests selalu ada di requirements, ini hanya jaga-jaga
    requests = None

CSV_CADANGAN = "nilai_lokal.csv"


def _url():
    try:
        return st.secrets.get("APPS_SCRIPT_URL", "").strip()
    except Exception:
        return ""


def _simpan_csv(baris):
    baru = not os.path.exists(CSV_CADANGAN)
    with open(CSV_CADANGAN, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(baris.keys()))
        if baru:
            w.writeheader()
        w.writerow(baris)


def kirim_nilai(identitas, kegiatan, skor, benar, total, detail=None):
    """Kirim satu catatan nilai. Kembalikan (sukses: bool, pesan: str)."""
    baris = {
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nama": identitas.get("nama", ""),
        "npm": identitas.get("npm", ""),
        "semester": identitas.get("semester", ""),
        "mata_kuliah": identitas.get("mk", ""),
        "kegiatan": kegiatan,
        "skor": round(float(skor), 2),
        "benar": benar,
        "total": total,
        "detail": json.dumps(detail, ensure_ascii=False) if detail else "",
    }

    url = _url()
    if url and requests is not None:
        try:
            r = requests.post(url, json=baris, timeout=12)
            if r.status_code == 200:
                return True, "Nilai berhasil tersimpan ke data dosen."
            return False, f"Server membalas status {r.status_code}. Nilai disimpan ke cadangan lokal."
        except Exception as e:
            _simpan_csv(baris)
            return False, f"Koneksi ke server gagal ({e}). Nilai disimpan ke cadangan lokal."

    # URL belum diatur: simpan lokal saja
    _simpan_csv(baris)
    if not url:
        return False, ("Penyimpanan online belum diatur dosen. Nilai dicatat ke cadangan "
                       "lokal. Tunjukkan PDF hasil ke dosen sebagai bukti.")
    return False, "Nilai disimpan ke cadangan lokal."


def kirim_file(nama_file, isi_base64, info):
    """Kirim file proposal (base64) ke Drive dosen lewat Apps Script (aksi=upload).
    Kembalikan (sukses, pesan). Best-effort: kegagalan tidak menghentikan submission."""
    url = _url()
    if not url or requests is None:
        return False, "Pengunggahan file ke Drive belum diatur. File tidak terkirim, tetapi data proyek tetap dicatat."
    payload = {
        "aksi": "upload",
        "nama_file": nama_file,
        "isi_base64": isi_base64,
        "kelompok": info.get("kelompok", ""),
        "judul": info.get("judul", ""),
    }
    try:
        r = requests.post(url, json=payload, timeout=30)
        if r.status_code == 200:
            return True, "File proposal berhasil diunggah ke Drive dosen."
        return False, f"Server membalas status {r.status_code}. Coba unggah ulang nanti."
    except Exception as e:
        return False, f"Gagal mengunggah file ({e})."


def ambil_rekap(pin):
    """Untuk dashboard dosen: ambil seluruh baris nilai dari Google Sheet (aksi=rekap)."""
    url = _url()
    if not url or requests is None:
        return None, "URL Apps Script belum diatur."
    try:
        r = requests.get(url, params={"aksi": "rekap", "pin": pin}, timeout=15)
        if r.status_code == 200:
            try:
                js = r.json()
            except Exception:
                return None, "Respons server bukan JSON. Periksa versi apps_script.gs."
            if isinstance(js, dict) and js.get("status") == "tolak":
                return None, "PIN ditolak server."
            return js, "ok"
        return None, f"Status {r.status_code} dari server."
    except Exception as e:
        return None, f"Gagal mengambil rekap ({e})."


def baca_cadangan():
    """Untuk panel dosen: baca seluruh nilai cadangan lokal."""
    if not os.path.exists(CSV_CADANGAN):
        return []
    with open(CSV_CADANGAN, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
