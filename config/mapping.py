"""
Konfigurasi pemetaan kolom Excel/CSV ke elemen HTML di portal SATUSEHAT.

CATATAN:
Semua selector di bawah ini masih berupa placeholder contoh.
Setelah mendapatkan daftar kolom final dari dokter dan hasil Inspect Element
dari halaman CKG SATUSEHAT, sesuaikan nilai `TARGET_URL`, `SELECTORS`, dan
`FIELD_MAPPINGS` di file ini.
"""

from pathlib import Path

# URL halaman input skrining CKG di SATUSEHAT
# Saat ini diarahkan ke halaman simulasi lokal untuk uji coba.
# TODO: Ganti dengan URL halaman input CKG SATUSEHAT saat siap produksi
TARGET_URL = (
    Path(__file__).resolve().parent.parent / "test_mock" / "mock_form.html"
).as_uri()

# Pengaturan jeda waktu acak antar aksi (dalam detik) agar tidak dianggap spam
DELAY_MIN_SEC = 1.0
DELAY_MAX_SEC = 3.0

# Batas waktu tunggu elemen muncul (dalam milidetik)
WAIT_TIMEOUT_MS = 15000

# Lokasi folder profil browser agar sesi login SATUSEHAT tersimpan
BROWSER_PROFILE_DIR = "browser_profile"

# Selector elemen utama alur pencarian & penyimpanan
# TODO: Ganti semua selector di bawah sesuai hasil Inspect Element SATUSEHAT
SELECTORS = {
    "nik_input": 'input[name="nik"]',
    "search_button": 'button:has-text("Cari")',
    "loading_indicator": ".loading-spinner",  # Opsional: kosongkan "" jika tidak ada
    "patient_loaded_marker": 'input[name="berat_badan"]',  # Elemen yang menandakan data pasien sudah siap
    "save_button": 'button:has-text("Simpan")',
    "success_toast": '.toast-success, :text("Berhasil")',
    "error_toast": '.toast-error, .alert-danger',
}

# Pemetaan kolom Excel/CSV ke field formulir web SATUSEHAT
# Tipe field yang didukung: "text", "number", "dropdown", "radio", "date"
# TODO: Sesuaikan daftar ini dengan kolom final dari pihak dokter
FIELD_MAPPINGS = [
    {
        "excel_column": "Nama_Lengkap",
        "field_type": "text",
        "selector": 'input[name="nama_lengkap"]',
        "required": True,
    },
    {
        "excel_column": "Tanggal_Lahir",
        "field_type": "date",
        "selector": 'input[name="tanggal_lahir"]',
        "required": True,
    },
    {
        "excel_column": "Jenis_Kelamin",
        "field_type": "dropdown",
        "selector": 'select[name="jenis_kelamin"]',
        "required": True,
    },
    {
        "excel_column": "Riwayat_Merokok",
        "field_type": "radio",
        "selector": 'input[name="merokok"][value="{value}"]',
        "required": True,
    },
    {
        "excel_column": "Berat_Badan",
        "field_type": "number",
        "selector": 'input[name="berat_badan"]',
        "required": True,
    },
    {
        "excel_column": "Tinggi_Badan",
        "field_type": "number",
        "selector": 'input[name="tinggi_badan"]',
        "required": True,
    },
    {
        "excel_column": "Tekanan_Darah_Sistolik",
        "field_type": "number",
        "selector": 'input[name="sistolik"]',
        "required": True,
    },
    {
        "excel_column": "Tekanan_Darah_Diastolik",
        "field_type": "number",
        "selector": 'input[name="diastolik"]',
        "required": True,
    },
    {
        "excel_column": "Catatan",
        "field_type": "text",
        "selector": 'input[name="catatan"]',
        "required": False,
    },
]

# Nama kolom NIK di file Excel/CSV
NIK_COLUMN = "NIK"

