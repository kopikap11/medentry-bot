"""Titik masuk utama aplikasi automasi input data CKG ke SATUSEHAT."""

from pathlib import Path
from playwright.sync_api import sync_playwright

from config.mapping import NIK_COLUMN, TARGET_URL
from core.browser import launch_persistent_browser, random_delay
from core.form_filler import process_patient_row
from core.logger import ResultLogger
from core.reader import load_patient_data, validate_columns


DEFAULT_INPUT_FILE = "data/contoh_data_ckg.csv"


def main() -> None:
    print("=== Automasi Input Data CKG SATUSEHAT ===")
    user_input = input(
        f"Masukkan path file Excel/CSV (Enter untuk default '{DEFAULT_INPUT_FILE}'): "
    ).strip()
    file_path = user_input or DEFAULT_INPUT_FILE

    df = load_patient_data(file_path)
    missing_cols = validate_columns(df)
    if missing_cols:
        print(f"[ERROR] Kolom wajib berikut tidak ditemukan di file: {missing_cols}")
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

        print("\n--- LANGKAH MANUAL OPERATOR ---")
        print("1. Silakan login ke akun SATUSEHAT Anda di browser yang terbuka.")
        print("2. Buka halaman input formulir skrining CKG.")
        input("3. Jika sudah siap, tekan ENTER di terminal ini untuk memulai...")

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

        print("\n=== PROSES SELESAI ===")
        print(f"Total: {total_rows} | Berhasil: {success_count} | Gagal: {fail_count}")
        print(f"Log tersimpan di:\n- {logger.xlsx_path}\n- {logger.csv_path}")
        input("Tekan ENTER untuk menutup browser...")
        context.close()


if __name__ == "__main__":
    main()

