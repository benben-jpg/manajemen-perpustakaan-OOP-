"""Proses bisnis pengajuan peminjaman: anggota mengajukan, admin menyetujui/menolak."""
from datetime import date

from app.exceptions import AnggotaNonaktifError, PengajuanError, PinjamanGandaError, StokHabisError
from app.models.pengajuan import Pengajuan


class PengajuanService:
    def __init__(self, pengajuan_repo, peminjaman_service, koleksi_repo, anggota_repo):
        self._pengajuan, self._peminjaman = pengajuan_repo, peminjaman_service
        self._koleksi, self._anggota = koleksi_repo, anggota_repo

    def ajukan(self, id_anggota, kode, tgl=None):
        tgl = tgl or date.today()
        a, k = self._anggota.ambil(id_anggota), self._koleksi.ambil(kode)
        if not a.aktif:
            raise AnggotaNonaktifError(f"Anggota {a.id} berstatus nonaktif.")                  
        if not k.tersedia():
            raise StokHabisError(f"Stok '{k.judul}' habis.")                                   
        if any(p.kode_koleksi == k.kode and p.aktif() for p in self._peminjaman.riwayat_anggota(a.id)):
            raise PinjamanGandaError("Koleksi yang sama belum dikembalikan.")                  
        if any(p.id_anggota == a.id and p.kode_koleksi == k.kode and p.menunggu()
               for p in self._pengajuan.muat_semua()):
            raise PengajuanError("Pengajuan koleksi ini masih menunggu persetujuan admin.")
        pg = Pengajuan(self._pengajuan.nomor_berikut("R"), a.id, k.kode, tgl)
        self._pengajuan.simpan(pg)
        return pg

    def setujui(self, id_pengajuan, tgl=None):
        tgl = tgl or date.today()
        pg = self._pengajuan.ambil(id_pengajuan)
        pg.pastikan_menunggu()
        # aturan stok, batas pinjam, anggota aktif, dan pinjaman ganda dicek ulang oleh pinjam()
        pinjaman = self._peminjaman.pinjam(pg.id_anggota, pg.kode_koleksi, tgl)
        pg.setujui(tgl, pinjaman.id)
        self._pengajuan.simpan(pg)
        return pg

    def tolak(self, id_pengajuan, catatan="", tgl=None):
        pg = self._pengajuan.ambil(id_pengajuan)
        pg.tolak(tgl or date.today(), catatan)
        self._pengajuan.simpan(pg)
        return pg

    def daftar(self): 
        return self._pengajuan.muat_semua()

    def daftar_menunggu(self): 
        return [p for p in self._pengajuan.muat_semua() if p.menunggu()]

    def daftar_anggota(self, id_anggota):
        return [p for p in self._pengajuan.muat_semua() if p.id_anggota == id_anggota]
