from abc import ABC, abstractmethod
from datetime import timedelta

from app.exceptions import ValidasiError
from app.models.registri import Registri
from app.validasi import angka, teks

JENIS_KOLEKSI = Registri("koleksi")


class Koleksi(ABC):
    JENIS = None  

    def __init__(self, kode, judul, pengarang, stok_total, stok_tersedia=None):
        self.__kode = teks(kode, "Kode")
        self.__judul = teks(judul, "Judul")
        self.__pengarang = teks(pengarang, "Pengarang")
        self.__stok_total = angka(stok_total, "Stok total")
        self.__stok_tersedia = self.__stok_total if stok_tersedia is None \
            else angka(stok_tersedia, "Stok tersedia")
        if self.__stok_tersedia > self.__stok_total:
            raise ValidasiError("Stok tersedia melebihi stok total.")

    kode = property(lambda s: s.__kode)
    stok_total = property(lambda s: s.__stok_total)
    stok_tersedia = property(lambda s: s.__stok_tersedia)

    @property
    def judul(self):
        return self.__judul

    @judul.setter
    def judul(self, v):
        self.__judul = teks(v, "Judul")

    @property
    def pengarang(self):
        return self.__pengarang

    @pengarang.setter
    def pengarang(self, v):
        self.__pengarang = teks(v, "Pengarang")

    @abstractmethod
    def durasi_pinjam(self):
        ...

    @abstractmethod
    def tarif_denda(self):
        ...

    def jenis(self):
        return self.JENIS

    def tersedia(self):
        return self.__stok_tersedia > 0

    def kurangi_stok(self):          # B9
        if self.__stok_tersedia <= 0:
            raise ValidasiError("Stok tidak bisa kurang dari 0.")
        self.__stok_tersedia -= 1

    def tambah_stok(self):           # B9
        if self.__stok_tersedia >= self.__stok_total:
            raise ValidasiError("Stok tersedia melebihi stok total.")
        self.__stok_tersedia += 1

    def ubah_stok_total(self, baru):
        baru = angka(baru, "Stok total")
        dipinjam = self.__stok_total - self.__stok_tersedia
        if baru < dipinjam:
            raise ValidasiError(f"Stok total tidak boleh di bawah jumlah yang sedang dipinjam ({dipinjam}).")
        self.__stok_total, self.__stok_tersedia = baru, baru - dipinjam

    def hitung_jatuh_tempo(self, tgl):   # B6
        return tgl + timedelta(days=self.durasi_pinjam())


def buat_koleksi(jenis, *args, **kw):
    return JENIS_KOLEKSI.buat(jenis, *args, **kw)
