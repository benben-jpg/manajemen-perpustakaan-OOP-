from abc import abstractmethod

from app.exceptions import DataTidakDitemukanError, ValidasiError
from app.repositories.kontrak import Repository
from app.repositories.penyimpanan import PenyimpananCsv


def isi(baris, kolom):
    return (baris[kolom] or "").strip()


class RepositoryTersimpan(Repository):
    KOLOM = []

    def __init__(self, path=None, penyimpanan=None):
        if penyimpanan is None:
            if path is None:
                raise ValidasiError("Repository membutuhkan path file atau objek penyimpanan.")
            penyimpanan = PenyimpananCsv(path, self.KOLOM)
        self._penyimpanan = penyimpanan

    @abstractmethod
    def _dari_baris(self, baris):
        pass

    @abstractmethod
    def _ke_baris(self, obj):
        pass

    def muat_semua(self):
        hasil = []
        for nomor, baris in enumerate(self._penyimpanan.baca(), start=2):
            try:
                hasil.append(self._dari_baris(baris))
            except ValidasiError as e:
                raise ValidasiError(f"{self._penyimpanan.nama} baris {nomor}: {e}")
            except KeyError as e:
                raise ValidasiError(f"{self._penyimpanan.nama} baris {nomor}: kolom {e} tidak ditemukan.")
        return hasil

    def _simpan_semua(self, daftar):
        self._penyimpanan.tulis([self._ke_baris(obj) for obj in daftar])

    def _kunci(self, obj):
        return str(self._ke_baris(obj)[self.KOLOM[0]]).strip().upper()

    def cari(self, kunci):
        kunci = str(kunci).strip().upper()
        for obj in self.muat_semua():
            if self._kunci(obj) == kunci:
                return obj
        return None

    def tambah(self, obj):
        daftar = self.muat_semua()
        kunci = self._kunci(obj)
        if any(self._kunci(x) == kunci for x in daftar):
            raise ValidasiError(f"Data dengan kunci '{kunci}' sudah ada di {self._penyimpanan.nama}.")
        daftar.append(obj)
        self._simpan_semua(daftar)

    def perbarui(self, obj):
        daftar = self.muat_semua()
        kunci = self._kunci(obj)
        for i, lama in enumerate(daftar):
            if self._kunci(lama) == kunci:
                daftar[i] = obj
                self._simpan_semua(daftar)
                return
        raise DataTidakDitemukanError(f"Data dengan kunci '{kunci}' tidak ditemukan.")

    def hapus(self, kunci):
        kunci = str(kunci).strip().upper()
        daftar = self.muat_semua()
        sisa = [x for x in daftar if self._kunci(x) != kunci]
        if len(sisa) == len(daftar):
            raise DataTidakDitemukanError(f"Data dengan kunci '{kunci}' tidak ditemukan.")
        self._simpan_semua(sisa)

    def buat_kunci_baru(self, awalan, lebar=3):
        """Kunci berikutnya: nomor tertinggi + 1 (contoh P001, P002, ...)."""
        awalan = awalan.upper()
        tertinggi = 0
        for obj in self.muat_semua():
            kunci = self._kunci(obj)
            angka_kunci = kunci[len(awalan):]
            if kunci.startswith(awalan) and angka_kunci.isdigit():
                tertinggi = max(tertinggi, int(angka_kunci))
        return f"{awalan}{tertinggi + 1:0{lebar}d}"
