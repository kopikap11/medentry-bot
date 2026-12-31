"""Modul pengisian formulir web SATUSEHAT menggunakan Playwright."""

import pandas as pd
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from config.mapping import FIELD_MAPPINGS, NIK_COLUMN, SELECTORS, WAIT_TIMEOUT_MS
from core.browser import random_delay


def _is_empty(value) -> bool:
    """Mengecek apakah nilai sel dari Excel/CSV kosong."""
    if value is None or pd.isna(value):
        return True
    return str(value).strip() == ""


def _fill_single_field(page: Page, field_cfg: dict, raw_value) -> None:
    """Mengisi satu field formulir berdasarkan tipe field yang dikonfigurasi."""
    if _is_empty(raw_value):
        if field_cfg.get("required", False):
            raise ValueError(f"Kolom wajib '{field_cfg['excel_column']}' kosong.")
        return

    value = str(raw_value).strip()
    field_type = field_cfg["field_type"]
    selector = field_cfg["selector"]

    if field_type in ("text", "number", "date"):
        locator = page.locator(selector)
        locator.wait_for(state="visible", timeout=WAIT_TIMEOUT_MS)
        locator.fill(value)
    elif field_type == "dropdown":
        locator = page.locator(selector)
        locator.wait_for(state="visible", timeout=WAIT_TIMEOUT_MS)
        locator.select_option(label=value)
    elif field_type == "radio":
        target_selector = selector.format(value=value)
        locator = page.locator(target_selector)
        locator.wait_for(state="visible", timeout=WAIT_TIMEOUT_MS)
        locator.check()
    else:
        raise ValueError(f"Tipe field tidak dikenali: {field_type}")


def _wait_loading_finish(page: Page) -> None:
    """Menunggu indikator loading menghilang jika dikonfigurasi."""
    loading_sel = SELECTORS.get("loading_indicator", "").strip()
    if not loading_sel:
        return
    try:
        loading = page.locator(loading_sel)
        if loading.count() > 0 and loading.first.is_visible():
            loading.first.wait_for(state="hidden", timeout=WAIT_TIMEOUT_MS)
    except PlaywrightTimeoutError:
        pass


def process_patient_row(page: Page, row: dict) -> tuple[bool, str]:
    """
    Memproses satu baris data pasien:
    1. Cari pasien berdasarkan NIK
    2. Tunggu data pasien muncul
    3. Isi seluruh field formulir sesuai mapping
    4. Simpan dan tunggu konfirmasi berhasil
    """
    nik = str(row.get(NIK_COLUMN, "")).strip()
    if not nik:
        return False, "NIK kosong"

    try:
        # 1. Masukkan NIK dan klik Cari
        nik_input = page.locator(SELECTORS["nik_input"])
        nik_input.wait_for(state="visible", timeout=WAIT_TIMEOUT_MS)
        nik_input.fill(nik)
        random_delay()

        page.locator(SELECTORS["search_button"]).click()
        _wait_loading_finish(page)
        random_delay()

        error_sel = SELECTORS.get("error_toast", "").strip()
        if error_sel and page.locator(error_sel).count() > 0 and page.locator(error_sel).first.is_visible():
            err_text = page.locator(error_sel).first.inner_text().strip()
            return False, f"Pencarian gagal: {err_text}"

        # 2. Pastikan data pasien sudah termuat
        marker = SELECTORS.get("patient_loaded_marker", "").strip()
        if marker:
            page.locator(marker).wait_for(state="visible", timeout=WAIT_TIMEOUT_MS)

        # 3. Isi seluruh field formulir
        for field_cfg in FIELD_MAPPINGS:
            col_name = field_cfg["excel_column"]
            _fill_single_field(page, field_cfg, row.get(col_name))
            random_delay(0.5, 1.2)

        # 4. Klik tombol Simpan dan cek konfirmasi
        page.locator(SELECTORS["save_button"]).click()
        _wait_loading_finish(page)

        success_sel = SELECTORS.get("success_toast", "").strip()
        error_sel = SELECTORS.get("error_toast", "").strip()

        if success_sel:
            try:
                page.locator(success_sel).first.wait_for(
                    state="visible", timeout=WAIT_TIMEOUT_MS
                )
                return True, "Berhasil disimpan"
            except PlaywrightTimeoutError:
                if error_sel and page.locator(error_sel).count() > 0:
                    err_text = page.locator(error_sel).first.inner_text().strip()
                    return False, f"Pesan error web: {err_text}"
                return False, "Timeout menunggu konfirmasi berhasil"

        random_delay()
        return True, "Tombol Simpan diklik (tanpa verifikasi toast)"

    except PlaywrightTimeoutError as exc:
        return False, f"Elemen tidak ditemukan / timeout: {exc}"
    except Exception as exc:
        return False, str(exc)

