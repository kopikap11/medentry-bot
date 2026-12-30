# CKG Data Automation (SATUSEHAT)

Alat automasi pengisian formulir **Cek Kesehatan Gratis (CKG)** dari file Excel/CSV ke portal **SATUSEHAT** menggunakan **Python + Playwright**.

---

## Struktur Folder
```text
CKG Data Automation/
├── config/
│   └── mapping.py          # Pemetaan nama kolom Excel -> selector HTML SATUSEHAT
├── core/
│   ├── browser.py          # Pengaturan browser Playwright & delay acak (1-3 detik)
│   ├── form_filler.py      # Logika pencarian NIK, pengisian form, & klik Simpan
│   ├── logger.py           # Penyimpan log Berhasil/Gagal ke Excel & CSV secara real-time
│   └── reader.py           # Pembaca & validator file Excel/CSV
├── data/
│   └── contoh_data_ckg.csv # Contoh file data pasien (dummy)
├── logs/                   # Hasil log otomatis tersimpan di sini
├── main.py                 # Program utama
└── requirements.txt        # Daftar library Python
```

---

## Cara Pemasangan (Untuk Pemula)

1. **Pastikan Python 3.10+ sudah terpasang**
   Cek di terminal/PowerShell:
   ```powershell
   python --version
   ```
   Jika belum ada, unduh dari [python.org](https://www.python.org/downloads/) (centang **"Add Python to PATH"** saat instalasi).

2. **Buat Virtual Environment & Install Library**
   Jalankan perintah berikut di dalam folder proyek:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   playwright install chromium
   ```

---

## Cara Menyesuaikan Kolom & Halaman SATUSEHAT

Setelah mendapatkan daftar kolom final dari pihak dokter dan hasil **Inspect Element** dari portal SATUSEHAT:
1. Buka file `config/mapping.py`.
2. Ubah `TARGET_URL` menjadi URL halaman input CKG SATUSEHAT.
3. Sesuaikan `SELECTORS` (`nik_input`, `search_button`, `save_button`, `success_toast`, `error_toast`).
4. Sesuaikan daftar `FIELD_MAPPINGS` sesuai nama kolom Excel dan tipe input (`text`, `number`, `dropdown`, `radio`, `date`).

---

## Cara Menjalankan & Menguji

1. Aktifkan virtual environment (jika belum aktif):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
2. Jalankan program:
   ```powershell
   python main.py
   ```
3. Masukkan path file Excel/CSV Anda (atau tekan `Enter` untuk memakai file contoh).
4. Browser Chromium akan terbuka. **Login secara manual** ke SATUSEHAT dan buka halaman input CKG.
5. Kembali ke terminal, tekan **Enter** untuk mulai memproses data otomatis.
6. Setelah selesai, buka folder `logs/` untuk melihat laporan lengkap (`Berhasil` / `Gagal` beserta alasannya) dalam format `.xlsx` dan `.csv`.

