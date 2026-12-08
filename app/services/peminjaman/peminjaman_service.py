from datetime import date

from app.exceptions import (
    AnggotaNonaktifError, BatasPinjamError, DataTidakDitemukanError, PinjamanGandaError,
    StokHabisError,
)
from app.models import Peminjaman
from app.repositories import Repository, RepositoryBaca, RepositoryPeminjaman


class PeminjamanService:
    TAMBAHAN_HARI = 7  # B8

    def __init__(self, peminjaman_repo: RepositoryPeminjaman, koleksi_repo: Repository,
                 anggota_repo: RepositoryBaca, hari_ini=date.today):
        self._peminjaman = peminjaman_repo
        self._koleksi = koleksi_repo
        self._anggota = anggota_repo
        self._hari_ini = hari_ini  # dapat diganti saat pengujian

    def _ambil_anggota(self, id_anggota):
        a = self._anggota.cari(id_anggota)
        if a is None:
            raise DataTidakDitemukanError(f"Anggota dengan ID '{id_anggota}' tidak ditemukan.")
        return a

    def _ambil_koleksi(self, kode):
        k = self._koleksi.cari(kode)
        if k is None:
            raise DataTidakDitemukanError(f"Koleksi dengan kode '{kode}' tidak ditemukan.")
        return k

    def _ambil_peminjaman(self, id_peminjaman):
        p = self._peminjaman.cari(id_peminjaman)
        if p is None:
            raise DataTidakDitemukanError(f"Peminjaman dengan ID '{id_peminjaman}' tidak ditemukan.")
        return p

    # ---- proses 1: peminjaman ----
    def pinjam(self, id_anggota, kode_koleksi, tgl_pinjam=None):
        tgl = tgl_pinjam or self._hari_ini()
        anggota = self._ambil_anggota(id_anggota)
        koleksi = self._ambil_koleksi(kode_koleksi)

        if not anggota.aktif:                                              # B1
            raise AnggotaNonaktifError(f"Anggota '{anggota.nama}' berstatus nonaktif.")
        if not koleksi.tersedia():                                         # B2
            raise StokHabisError(f"Stok '{koleksi.judul}' sedang habis.")
        aktif = self._peminjaman.aktif_milik(anggota.id)
        if not anggota.boleh_meminjam(len(aktif)):                         # B3
            raise BatasPinjamError(
                f"Batas pinjam anggota {anggota.jenis()} adalah {anggota.batas_pinjam()} "
                f"koleksi, saat ini sudah {len(aktif)}."
            )
        if any(p.kode_koleksi.upper() == koleksi.kode.upper() for p in aktif):   # B4
            raise PinjamanGandaError(f"'{koleksi.judul}' sedang dipinjam anggota ini dan belum dikembalikan.")

        pinjaman = Peminjaman(
            self._peminjaman.buat_kunci_baru("P"), anggota.id, koleksi.kode,
            tgl, koleksi.hitung_jatuh_tempo(tgl),                          # B6
        )
        koleksi.kurangi_stok()                                             # B9
        self._koleksi.perbarui(koleksi)
        try:
            self._peminjaman.tambah(pinjaman)
        except Exception:
            koleksi.tambah_stok()  # batalkan perubahan stok agar kedua file tetap sinkron
            self._koleksi.perbarui(koleksi)
            raise
        return pinjaman

    # ---- proses 2: pengembalian ----
    def kembalikan(self, id_peminjaman, tgl_kembali=None):
        tgl = tgl_kembali or self._hari_ini()
        pinjaman = self._ambil_peminjaman(id_peminjaman)
        koleksi = self._ambil_koleksi(pinjaman.kode_koleksi)

        pinjaman.selesaikan(tgl, koleksi.tarif_denda())                    # B7
        koleksi.tambah_stok()                                              # B9
        self._koleksi.perbarui(koleksi)
        try:
            self._peminjaman.perbarui(pinjaman)
        except Exception:
            koleksi.kurangi_stok()
            self._koleksi.perbarui(koleksi)
            raise
        return pinjaman

    # ---- proses 3: perpanjangan ----
    def perpanjang(self, id_peminjaman, tgl=None):
        pinjaman = self._ambil_peminjaman(id_peminjaman)
        pinjaman.perpanjang(self.TAMBAHAN_HARI, tgl or self._hari_ini())   # B8
        self._peminjaman.perbarui(pinjaman)
        return pinjaman

    # ---- pelaporan ----
    def daftar_aktif(self):
        return [p for p in self._peminjaman.muat_semua() if p.aktif()]

    def daftar_terlambat(self, tgl=None):
        """Pinjaman aktif yang lewat jatuh tempo pada tanggal tersebut (kosong = hari ini)."""
        tgl = tgl or self._hari_ini()
        return [p for p in self._peminjaman.muat_semua() if p.terlambat(tgl)]

    def riwayat(self, id_anggota=None):
        semua = self._peminjaman.muat_semua()
        if str(id_anggota or "").strip():
            a = self._ambil_anggota(id_anggota)
            semua = [p for p in semua if p.id_anggota.upper() == a.id.upper()]
        return sorted(semua, key=lambda p: p.id)
