"""Model koleksi: Buku Umum, Majalah, Buku Referensi."""
from abc import ABC, abstractmethod
from datetime import timedelta

from app.exceptions import ValidasiError
from app.models.validasi import angka, teks


class Koleksi(ABC):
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

    @abstractmethod
    def jenis(self): 
        ...

    def tersedia(self): 
        return self.__stok_tersedia > 0

    def kurangi_stok(self):         
        if self.__stok_tersedia <= 0:
            raise ValidasiError("Stok tidak bisa kurang dari 0.")
        self.__stok_tersedia -= 1

    def tambah_stok(self):           
        if self.__stok_tersedia >= self.__stok_total:
            raise ValidasiError("Stok tersedia melebihi stok total.")
        self.__stok_tersedia += 1

    def ubah_stok_total(self, baru):
        baru = angka(baru, "Stok total")
        dipinjam = self.__stok_total - self.__stok_tersedia
        if baru < dipinjam:
            raise ValidasiError(f"Stok total tidak boleh di bawah jumlah yang sedang dipinjam ({dipinjam}).")
        self.__stok_total, self.__stok_tersedia = baru, baru - dipinjam

    def hitung_jatuh_tempo(self, tgl):   
        return tgl + timedelta(days=self.durasi_pinjam())


class BukuUmum(Koleksi):
    def durasi_pinjam(self): 
        return 14
    def tarif_denda(self): 
        return 10000
    def jenis(self): 
        return "umum"

class Majalah(Koleksi):
    def durasi_pinjam(self): 
        return 7
    def tarif_denda(self): 
        return 5000
    def jenis(self): 
        return "majalah"

class BukuReferensi(Koleksi):
    def durasi_pinjam(self): 
        return 3
    def tarif_denda(self): 
        return 15000
    def jenis(self): 
        return "referensi"

JENIS_KOLEKSI = {"umum": BukuUmum, "majalah": Majalah, "referensi": BukuReferensi}

def buat_koleksi(jenis, *args, **kw):
    jenis = str(jenis).strip().lower()
    if jenis not in JENIS_KOLEKSI:
        raise ValidasiError("Jenis koleksi harus: " + ", ".join(JENIS_KOLEKSI))
    return JENIS_KOLEKSI[jenis](*args, **kw)

