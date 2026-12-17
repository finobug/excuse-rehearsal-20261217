"""Alasan terlambat satu baris.

Menuliskan kalimat permintaan maafnya ke entry.txt di direktori
keluaran yang ditentukan oleh MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path


ALASAN = (
    "Sorry I'm late - I arrived early, then sat in the car "
    "rehearsing this apology until it was true."
)


def tulis_alasan() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    tujuan = folder / "entry.txt"
    tujuan.write_text(ALASAN, encoding="utf-8")
    assert tujuan.stat().st_size == len(ALASAN.encode("utf-8"))
    return tujuan


if __name__ == "__main__":
    tulis_alasan()
