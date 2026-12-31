"""Titik masuk utama aplikasi automasi input data CKG ke SATUSEHAT."""

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
from playwright.sync_api import sync_playwright

from config.mapping import NIK_COLUMN, TARGET_URL
from core.browser import launch_persistent_browser, random_delay
from core.form_filler import process_patient_row
from core.logger import ResultLogger
from core.reader import load_patient_data, validate_columns


def _create_tk_root() -> tk.Tk:
    """Membuat root Tkinter tersembunyi agar dialog selalu muncul di depan."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    return root


def _pick_input_file(root: tk.Tk) -> str:
    """Membuka jendela Windows untuk memilih file Excel atau CSV."""
    default_dir = Path("data").resolve()
    return filedialog.askopenfilename(
        parent=root,
        title="Pilih File Data Pasien (Excel / CSV)",
        initialdir=str(default_dir) if default_dir.exists() else None,
        filetypes=[
            ("Excel & CSV Files", "*.xlsx *.xls *.csv"),
            ("Excel Files", "*.xlsx *.xls"),
            ("CSV Files", "*.csv"),
            ("All Files", "*.*"),
        ],
    )


def main() -> None:
    root = _create_tk_root()

    try:
        file_path = _pick_input_file(root)
        if not file_path:
            print("Pemilihan file dibatalkan.")
            return

        df = load_patient_data(file_path)
        missing_cols = validate_columns(df)
        if missing_cols:
            msg = f"Kolom wajib berikut tidak ditemukan di file:\n{', '.join(missing_cols)}"
            print(f"[ERROR] {msg}")
            messagebox.showerror("Kolom Tidak Lengkap", msg, parent=root)
            return

        total_rows = len(df)
        print(f"Berhasil membaca {total_rows} baris data dari '{Path(file_path).name}'.")

        logger = ResultLogger()
        success_count = 0
        fail_count = 0

        with sync_playwright() as pw:
            context = launch_persistent_browser(pw, headless=False)
            page = context.pages[0] if context.pages else context.new_page()
            page.goto(TARGET_URL)

            ready = messagebox.askokcancel(
                "Siap Memulai Automasi?",
                f"File: {Path(file_path).name} ({total_rows} baris data)\n\n"
                "1. Pastikan Anda sudah login di browser yang terbuka.\n"
                "2. Pastikan sudah berada di halaman panel input.\n\n"
                "Klik OK untuk mulai mengisi data secara otomatis.",
                parent=root,
            )
            if not ready:
                print("Proses dibatalkan oleh operator.")
                context.close()
                return

            for idx, row in df.iterrows():
                row_num = int(idx) + 1
                nik = str(row.get(NIK_COLUMN, "")).strip()
                print(f"[{row_num}/{total_rows}] Memproses NIK: {nik} ...")

                ok, reason = process_patient_row(page, row.to_dict())
                logger.log_row(row_num, nik, ok, reason)

                if ok:
                    success_count += 1
                    print(f"   -> BERHASIL: {reason}")
                else:
                    fail_count += 1
                    print(f"   -> GAGAL: {reason}")

                if row_num < total_rows:
                    random_delay()

            summary = (
                f"Proses selesai!\n\n"
                f"Total Data : {total_rows}\n"
                f"Berhasil   : {success_count}\n"
                f"Gagal      : {fail_count}\n\n"
                f"Log tersimpan di:\n{logger.xlsx_path}"
            )
            print(f"\n=== PROSES SELESAI ===\n{summary}")
            messagebox.showinfo("Automasi Selesai", summary, parent=root)
            context.close()
    finally:
        root.destroy()


if __name__ == "__main__":
    main()
