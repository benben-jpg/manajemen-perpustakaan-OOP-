"""Model anggota: Mahasiswa, Dosen, Umum."""
from abc import ABC, abstractmethod

from app.exceptions import ValidasiError
from app.models.validasi import teks


class Anggota(ABC):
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

    @abstractmethod
    def jenis(self): 
        ...

    def nonaktifkan(self): 
        self.__aktif = False
    def aktifkan(self): 
        self.__aktif = True

    def boleh_meminjam(self, jumlah_aktif):     
        return self.__aktif and jumlah_aktif < self.batas_pinjam()


class Mahasiswa(Anggota):
    def batas_pinjam(self): 
        return 3
    def jenis(self): 
        return "mahasiswa"

class Dosen(Anggota):
    def batas_pinjam(self): 
        return 5
    def jenis(self): 
        return "dosen"

class Umum(Anggota):
    def batas_pinjam(self): 
        return 2
    def jenis(self): 
        return "umum"

JENIS_ANGGOTA = {"mahasiswa": Mahasiswa, "dosen": Dosen, "umum": Umum}

def buat_anggota(jenis, *args, **kw):
    jenis = str(jenis).strip().lower()
    if jenis not in JENIS_ANGGOTA:
        raise ValidasiError("Jenis anggota harus: " + ", ".join(JENIS_ANGGOTA))
    return JENIS_ANGGOTA[jenis](*args, **kw)

