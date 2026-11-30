from abc import ABC, abstractmethod
from datetime import date, timedelta
from app.exceptions import ValidasiError, PerpanjanganError

def angka(nilai, nama):
    try:
        n = int(nilai)
    except (TypeError, ValueError):
        raise ValidasiError(f"{nama} harus berupa bilangan bulat.")
    if n < 0:
        raise ValidasiError(f"{nama} tidak boleh negatif.")
    return n


def teks(nilai, nama):
    nilai = str(nilai).strip()
    if not nilai:
        raise ValidasiError(f"{nama} tidak boleh kosong.")
    return nilai


# KOLEKSI 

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

    def tersedia(self): return self.__stok_tersedia > 0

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

# ANGGOTA 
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


# PEMINJAMAN 
class Peminjaman:
    def __init__(self, id, id_anggota, kode_koleksi, tgl_pinjam, tgl_jatuh_tempo, tgl_kembali=None, sudah_diperpanjang=False, denda=0):
        self.id, self.id_anggota, self.kode_koleksi = id, id_anggota, kode_koleksi
        self.tgl_pinjam, self.tgl_jatuh_tempo = tgl_pinjam, tgl_jatuh_tempo
        self.tgl_kembali, self.sudah_diperpanjang, self.denda = tgl_kembali, sudah_diperpanjang, denda

    @property
    def status(self): 
        return "dipinjam" if self.tgl_kembali is None else "dikembalikan"

    def aktif(self): 
        return self.tgl_kembali is None

    def hari_terlambat(self, tgl):
        return max(0, (tgl - self.tgl_jatuh_tempo).days)

    def terlambat(self, tgl): 
        return self.aktif() and self.hari_terlambat(tgl) > 0

    def perpanjang(self, tambahan_hari=7, tgl=None):    
        tgl = tgl or date.today()
        if not self.aktif():
            raise PerpanjanganError("Peminjaman sudah dikembalikan.")
        if self.sudah_diperpanjang:
            raise PerpanjanganError("Peminjaman sudah pernah diperpanjang.")
        if self.terlambat(tgl):
            raise PerpanjanganError("Peminjaman sudah terlambat, tidak bisa diperpanjang.")
        self.tgl_jatuh_tempo += timedelta(days=tambahan_hari)
        self.sudah_diperpanjang = True

    def hitung_denda(self, tgl, tarif):                 
        return self.hari_terlambat(tgl) * tarif

    def selesaikan(self, tgl, tarif):
        if not self.aktif():
            raise ValidasiError("Peminjaman sudah dikembalikan.")
        if tgl < self.tgl_pinjam:
            raise ValidasiError("Tanggal kembali tidak boleh sebelum tanggal pinjam.")
        self.denda = self.hitung_denda(tgl, tarif)
        self.tgl_kembali = tgl