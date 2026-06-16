/**
 * SKRIP PENYIMPAN NILAI & LAYANAN - Ekonomi UMKM
 * Tempel kode ini di Google Apps Script milik Anda (script.google.com).
 *
 * Fungsi:
 *  - Menyimpan nilai Tugas/UAS/Proyek ke Google Sheet (doPost biasa).
 *  - Menerima unggahan file proposal ke folder Drive (doPost aksi="upload").
 *  - Memberi rekap nilai ke dashboard dosen (doGet aksi="rekap"&pin=...).
 *  - Memverifikasi keaslian sertifikat dari QR (doGet verifikasi=1&...).
 *
 * LANGKAH SINGKAT (versi lengkap di PANDUAN.md):
 *  1. Buat Google Sheet baru di folder Drive Anda, salin ID-nya ke SHEET_ID.
 *  2. (Opsional unggah file) salin ID folder Drive ke FOLDER_ID.
 *  3. Samakan SALT dan PIN dengan secrets di Streamlit
 *     (VERIFIKASI_SALT & DOSEN_PIN).
 *  4. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone.
 *  5. Salin "Web app URL" ke st.secrets["APPS_SCRIPT_URL"] di Streamlit.
 */

var SHEET_ID = "GANTI_DENGAN_ID_SHEET_ANDA";
var FOLDER_ID = "1-_wo3zeCscLmyQl1B3H69WuAY6H_bBBA"; // folder Drive tujuan proposal
var SHEET_NAMA = "Nilai";
var SALT = "umkm-ardiansyah-2026";   // HARUS sama dengan VERIFIKASI_SALT di Streamlit
var PIN = "umkm2026";                // HARUS sama dengan DOSEN_PIN di Streamlit

function _sheet() {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var sheet = ss.getSheetByName(SHEET_NAMA);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAMA);
    sheet.appendRow(["waktu", "nama", "npm", "semester", "mata_kuliah",
                     "kegiatan", "skor", "benar", "total", "detail"]);
  }
  return sheet;
}

function _json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);

    // --- Unggah file proposal ke Drive ---
    if (data.aksi === "upload") {
      var folder = DriveApp.getFolderById(FOLDER_ID);
      var bytes = Utilities.base64Decode(data.isi_base64);
      var blob = Utilities.newBlob(bytes, MimeType.PLAIN_TEXT,
                  (data.kelompok || "Kelompok") + "_" + (data.nama_file || "proposal"));
      folder.createFile(blob);
      return _json({status: "ok", pesan: "file tersimpan"});
    }

    // --- Simpan nilai ---
    _sheet().appendRow([
      data.waktu || new Date(),
      data.nama || "", data.npm || "", data.semester || "",
      data.mata_kuliah || "", data.kegiatan || "",
      data.skor || 0, data.benar || 0, data.total || 0, data.detail || ""
    ]);
    return _json({status: "ok"});
  } catch (err) {
    return _json({status: "error", pesan: String(err)});
  }
}

function doGet(e) {
  var p = (e && e.parameter) ? e.parameter : {};

  // --- Verifikasi sertifikat dari QR ---
  if (p.verifikasi) {
    var bahan = p.npm + "|" + p.keg + "|" + p.skor + "|" + p.tgl + "|" + SALT;
    var hash = _sha256_10(bahan);
    var cocok = (hash === String(p.token).toUpperCase());
    var html = cocok
      ? "<h2 style='color:green'>SERTIFIKAT VALID</h2><p>NPM " + p.npm + " - " + p.keg +
        " - Nilai " + p.skor + " (" + p.tgl + ")</p>"
      : "<h2 style='color:red'>TIDAK VALID</h2><p>Kode tidak cocok. Dokumen patut dicurigai.</p>";
    return HtmlService.createHtmlOutput(html);
  }

  // --- Rekap untuk dashboard dosen ---
  if (p.aksi === "rekap") {
    if (String(p.pin) !== PIN) return _json({status: "tolak"});
    var sheet = _sheet();
    var nilai = sheet.getDataRange().getValues();
    var head = nilai.shift();
    var out = nilai.map(function (r) {
      var o = {}; head.forEach(function (h, i) { o[h] = r[i]; }); return o;
    });
    return _json(out);
  }

  return ContentService.createTextOutput("Layanan Ekonomi UMKM aktif.");
}

function _sha256_10(teks) {
  var raw = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, teks, Utilities.Charset.UTF_8);
  var hex = "";
  for (var i = 0; i < raw.length; i++) {
    var b = (raw[i] < 0) ? raw[i] + 256 : raw[i];
    var s = b.toString(16);
    hex += (s.length === 1 ? "0" : "") + s;
  }
  return hex.substring(0, 10).toUpperCase();
}
