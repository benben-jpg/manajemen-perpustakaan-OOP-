from abc import ABC, abstractmethod

from app.models.registri import Registri
from app.validasi import teks

JENIS_ANGGOTA = Registri("anggota")


class Anggota(ABC):
    JENIS = None  

    def __init__(self, id, nama, aktif=True):
        self.__id = teks(id, "ID")
        self.__nama = teks(nama, "Nama")
        self.__aktif = bool(aktif)

    id = property(lambda s: s.__id)
    aktif = property(lambda s: s.__aktif)

    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, v):
        self.__nama = teks(v, "Nama")

    @abstractmethod
    def batas_pinjam(self):
        ...

    def jenis(self):
        return self.JENIS

    def nonaktifkan(self):
        self.__aktif = False

    def aktifkan(self):
        self.__aktif = True

    def boleh_meminjam(self, jumlah_aktif):
        return self.__aktif and jumlah_aktif < self.batas_pinjam()


def buat_anggota(jenis, *args, **kw):
    return JENIS_ANGGOTA.buat(jenis, *args, **kw)
