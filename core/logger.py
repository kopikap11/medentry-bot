"""Modul pencatatan log hasil automasi ke file CSV dan Excel."""

from datetime import datetime
from pathlib import Path
import pandas as pd


class ResultLogger:
    """Menyimpan status Berhasil/Gagal setiap baris secara langsung ke folder logs/."""

    def __init__(self, log_dir: str = "logs") -> None:
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.csv_path = self.log_dir / f"log_ckg_{timestamp}.csv"
        self.xlsx_path = self.log_dir / f"log_ckg_{timestamp}.xlsx"
        self.records: list[dict] = []

    def log_row(self, row_number: int, nik: str, success: bool, reason: str) -> None:
        """Mencatat satu baris hasil dan langsung menyimpannya ke disk."""
        self.records.append(
            {
                "No": row_number,
                "NIK": nik,
                "Status": "Berhasil" if success else "Gagal",
                "Keterangan": reason,
                "Waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        )
        df = pd.DataFrame(self.records)
        df.to_csv(self.csv_path, index=False, encoding="utf-8-sig")
        df.to_excel(self.xlsx_path, index=False)

