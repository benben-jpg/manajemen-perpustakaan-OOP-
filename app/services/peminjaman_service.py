"""Proses bisnis peminjaman, pengembalian, perpanjangan."""
from datetime import date

from app.exceptions import AksesDitolakError, AnggotaNonaktifError, BatasPinjamError, PinjamanGandaError, StokHabisError
from app.models.peminjaman import Peminjaman


class PeminjamanService:
    def __init__(self, peminjaman_repo, koleksi_repo, anggota_repo):
        self._pinjam, self._koleksi, self._anggota = peminjaman_repo, koleksi_repo, anggota_repo

    def pinjam(self, id_anggota, kode, tgl=None):
        tgl = tgl or date.today()
        a, k = self._anggota.ambil(id_anggota), self._koleksi.ambil(kode)
        if not a.aktif:
            raise AnggotaNonaktifError(f"Anggota {a.id} berstatus nonaktif.")                    
        if not k.tersedia():
            raise StokHabisError(f"Stok '{k.judul}' habis.")                                    
        aktif = self._pinjam.aktif_milik(a.id)
        if not a.boleh_meminjam(len(aktif)):
            raise BatasPinjamError(f"Batas pinjam {a.jenis()} ({a.batas_pinjam()}) tercapai.")   
        if any(p.kode_koleksi == k.kode for p in aktif):
            raise PinjamanGandaError("Koleksi yang sama belum dikembalikan.")                    
        p = Peminjaman(self._pinjam.nomor_berikut("P"), a.id, k.kode, tgl, k.hitung_jatuh_tempo(tgl))
        k.kurangi_stok()                                                                        
        self._koleksi.simpan(k)     
        self._pinjam.simpan(p)
        return p

    def kembalikan(self, id_peminjaman, tgl=None):
        tgl = tgl or date.today()
        p = self._pinjam.ambil(id_peminjaman)
        k = self._koleksi.ambil(p.kode_koleksi)
        p.selesaikan(tgl, k.tarif_denda())                                                      
        k.tambah_stok()                                                                          
        self._koleksi.simpan(k)
        self._pinjam.simpan(p)
        return p

    def perpanjang(self, id_peminjaman, tgl=None):
        p = self._pinjam.ambil(id_peminjaman)
        p.perpanjang(7, tgl or date.today())                                                     
        self._pinjam.simpan(p)
        return p

    def daftar_aktif(self): 
        return [p for p in self._pinjam.muat_semua() if p.aktif()]

    def daftar_terlambat(self, tgl=None):
        tgl = tgl or date.today()
        return [p for p in self._pinjam.muat_semua() if p.terlambat(tgl)]

    def riwayat(self): 
        return self._pinjam.muat_semua()

    def riwayat_anggota(self, id_anggota):
        return [p for p in self._pinjam.muat_semua() if p.id_anggota == id_anggota]

    def pastikan_milik(self, id_peminjaman, id_anggota):
        """Pengguna hanya boleh mengurus peminjamannya sendiri."""
        p = self._pinjam.ambil(id_peminjaman)
        if p.id_anggota != id_anggota:
            raise AksesDitolakError("Peminjaman tersebut bukan milik Anda.")
        return p
