"""Repository dasar berbasis CSV."""
import csv
from abc import ABC, abstractmethod
from pathlib import Path

from app.exceptions import DataTidakDitemukanError, ValidasiError


class CsvRepository(ABC):
    KUNCI = "id"

    def __init__(self, path, fieldnames):
        self._path, self._fieldnames = Path(path), fieldnames
        self._path.parent.mkdir(parents=True, exist_ok=True)
        if not self._path.exists() or self._path.stat().st_size == 0:
            self.simpan_semua([])

    def muat_semua(self):
        with open(self._path, newline="", encoding="utf-8") as f:
            try:
                return [self._dari_baris(b) for b in csv.DictReader(f)]
            except (KeyError, ValueError) as e:
                raise ValidasiError(f"File {self._path.name} rusak/tidak valid: {e}")

    def simpan_semua(self, daftar):
        with open(self._path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=self._fieldnames)
            w.writeheader()
            w.writerows(self._ke_baris(o) for o in daftar)

    def cari(self, kunci):
        return next((o for o in self.muat_semua() if getattr(o, self.KUNCI) == kunci), None)

    def ambil(self, kunci):
        o = self.cari(kunci)
        if o is None:
            raise DataTidakDitemukanError(f"Data '{kunci}' tidak ditemukan.")
        return o

    def simpan(self, obj):
        daftar, k = self.muat_semua(), getattr(obj, self.KUNCI)
        for i, o in enumerate(daftar):
            if getattr(o, self.KUNCI) == k:
                daftar[i] = obj
                break
        else:
            daftar.append(obj)
        self.simpan_semua(daftar)

    def hapus(self, kunci):
        self.simpan_semua([o for o in self.muat_semua() if getattr(o, self.KUNCI) != kunci])

    def nomor_berikut(self, prefix):
        angka = [int(getattr(o, self.KUNCI)[len(prefix):]) for o in self.muat_semua()
                 if getattr(o, self.KUNCI).startswith(prefix) and getattr(o, self.KUNCI)[len(prefix):].isdigit()]
        return f"{prefix}{max(angka, default=0) + 1:03d}"

    @abstractmethod
    def _dari_baris(self, baris): 
        ...

    @abstractmethod
    def _ke_baris(self, obj): 
        ...

