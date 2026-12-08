"""Titik masuk aplikasi perpustakaan. Jalankan: python main.py"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from app.bootstrap import bangun_aplikasi

FOLDER_DATA = Path(__file__).resolve().parent / "data"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  
    bangun_aplikasi(FOLDER_DATA).jalankan()


if __name__ == "__main__":
    main()
