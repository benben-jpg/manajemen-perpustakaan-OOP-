from datetime import date

from app.exceptions import (
    AnggotaNonaktifError, DataTidakDitemukanError, PengajuanError, PinjamanGandaError,
    StokHabisError,
)
from app.models import Pengajuan
from app.repositories import Repository, RepositoryBaca
from app.services.peminjaman import PeminjamanService


class PengajuanService:
    """Anggota mengajukan pinjam; admin menyetujui (jadi peminjaman) atau menolak."""

    def __init__(self, pengajuan_repo: Repository, peminjaman_service: PeminjamanService,
                 koleksi_repo: RepositoryBaca, anggota_repo: RepositoryBaca, hari_ini=date.today):
        self._pengajuan = pengajuan_repo
        self._peminjaman = peminjaman_service
        self._koleksi = koleksi_repo
        self._anggota = anggota_repo
        self._hari_ini = hari_ini

    def _ambil(self, id_pengajuan):
        p = self._pengajuan.cari(id_pengajuan)
        if p is None:
            raise DataTidakDitemukanError(f"Pengajuan dengan ID '{id_pengajuan}' tidak ditemukan.")
        return p

    def ajukan(self, id_anggota, kode_koleksi, tgl=None):
        tgl = tgl or self._hari_ini()
        anggota = self._anggota.cari(id_anggota)
        if anggota is None:
            raise DataTidakDitemukanError(f"Anggota dengan ID '{id_anggota}' tidak ditemukan.")
        koleksi = self._koleksi.cari(kode_koleksi)
        if koleksi is None:
            raise DataTidakDitemukanError(f"Koleksi dengan kode '{kode_koleksi}' tidak ditemukan.")

        if not anggota.aktif:
            raise AnggotaNonaktifError(f"Anggota '{anggota.nama}' berstatus nonaktif.")
        if not koleksi.tersedia():
            raise StokHabisError(f"Stok '{koleksi.judul}' sedang habis.")
        if any(p.aktif() and p.kode_koleksi.upper() == koleksi.kode.upper()
               for p in self._peminjaman.riwayat(anggota.id)):
            raise PinjamanGandaError(f"'{koleksi.judul}' sedang Anda pinjam dan belum dikembalikan.")
        if any(p.menunggu() and p.id_anggota.upper() == anggota.id.upper()
               and p.kode_koleksi.upper() == koleksi.kode.upper()
               for p in self._pengajuan.muat_semua()):
            raise PengajuanError(f"Pengajuan '{koleksi.judul}' masih menunggu persetujuan admin.")

        pengajuan = Pengajuan(self._pengajuan.buat_kunci_baru("R"), anggota.id, koleksi.kode, tgl)
        self._pengajuan.tambah(pengajuan)
        return pengajuan

    def setujui(self, id_pengajuan, tgl=None):
        """Jadikan peminjaman. Semua aturan bisnis (stok, batas, nonaktif, ganda) dicek ulang
        oleh PeminjamanService.pinjam, jadi pengajuan yang tidak lagi layak gagal di sini."""
        tgl = tgl or self._hari_ini()
        pengajuan = self._ambil(id_pengajuan)
        pengajuan.pastikan_menunggu()
        pinjaman = self._peminjaman.pinjam(pengajuan.id_anggota, pengajuan.kode_koleksi, tgl)
        pengajuan.setujui(tgl, pinjaman.id)
        self._pengajuan.perbarui(pengajuan)
        return pengajuan

    def tolak(self, id_pengajuan, catatan="", tgl=None):
        pengajuan = self._ambil(id_pengajuan)
        pengajuan.tolak(tgl or self._hari_ini(), catatan)
        self._pengajuan.perbarui(pengajuan)
        return pengajuan

    def daftar(self):
        return sorted(self._pengajuan.muat_semua(), key=lambda p: p.id)

    def daftar_menunggu(self):
        return [p for p in self.daftar() if p.menunggu()]

    def daftar_anggota(self, id_anggota):
        kunci = str(id_anggota).strip().upper()
        return [p for p in self.daftar() if p.id_anggota.upper() == kunci]
