"""Modul pembaca dan validator file Excel/CSV."""

from pathlib import Path
import pandas as pd

from config.mapping import FIELD_MAPPINGS, NIK_COLUMN


def load_patient_data(file_path: str) -> pd.DataFrame:
    """Membaca file .xlsx, .xls, atau .csv dengan menjaga NIK tetap sebagai teks."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File input tidak ditemukan: {file_path}")

    suffix = path.suffix.lower()
    dtype_map = {NIK_COLUMN: str}

    if suffix == ".csv":
        df = pd.read_csv(path, dtype=dtype_map)
    elif suffix in (".xlsx", ".xls"):
        df = pd.read_excel(path, dtype=dtype_map)
    else:
        raise ValueError(f"Format file tidak didukung: {suffix}. Gunakan .xlsx atau .csv")

    if NIK_COLUMN in df.columns:
        df[NIK_COLUMN] = df[NIK_COLUMN].fillna("").astype(str).str.strip()

    return df


def validate_columns(df: pd.DataFrame) -> list[str]:
    """Mengembalikan daftar kolom wajib yang belum ada di file input."""
    required = [NIK_COLUMN] + [
        cfg["excel_column"] for cfg in FIELD_MAPPINGS if cfg.get("required", False)
    ]
    return [col for col in required if col not in df.columns]

