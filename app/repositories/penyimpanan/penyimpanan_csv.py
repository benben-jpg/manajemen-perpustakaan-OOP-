import csv
import os
from pathlib import Path

from app.exceptions import ValidasiError
from app.repositories.penyimpanan.penyimpanan import Penyimpanan


class PenyimpananCsv(Penyimpanan):
    def __init__(self, path, kolom):
        self._path = Path(path)
        self._kolom = list(kolom)
        self.nama = self._path.name
        self._path.parent.mkdir(parents=True, exist_ok=True)
        if not self._path.exists() or self._path.stat().st_size == 0:
            self.tulis([])  # buat file berisi header saja

    def baca(self):
        with open(self._path, newline="", encoding="utf-8-sig") as f:
            pembaca = csv.DictReader(f)
            hilang = [k for k in self._kolom if k not in (pembaca.fieldnames or [])]
            if hilang:
                raise ValidasiError(f"{self.nama}: kolom {', '.join(hilang)} tidak ditemukan.")
            return list(pembaca)

    def tulis(self, baris):
        sementara = self._path.with_name(self._path.name + ".tmp")
        with open(sementara, "w", newline="", encoding="utf-8") as f:
            penulis = csv.DictWriter(f, fieldnames=self._kolom)
            penulis.writeheader()
            penulis.writerows(baris)
        os.replace(sementara, self._path)
