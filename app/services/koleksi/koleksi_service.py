from app.exceptions import DataTerpakaiError, DataTidakDitemukanError
from app.models import buat_koleksi
from app.repositories import Repository, RepositoryPeminjaman


class KoleksiService:
    def __init__(self, koleksi_repo: Repository, peminjaman_repo: RepositoryPeminjaman):
        self._koleksi = koleksi_repo
        self._peminjaman = peminjaman_repo

    def _ambil(self, kode):
        k = self._koleksi.cari(kode)
        if k is None:
            raise DataTidakDitemukanError(f"Koleksi dengan kode '{kode}' tidak ditemukan.")
        return k

    def tambah(self, data):
        """data: jenis, judul, pengarang, stok_total, dan kode (kosong = dibuat otomatis)."""
        kode = str(data.get("kode", "")).strip() or self._koleksi.buat_kunci_baru("K")
        k = buat_koleksi(
            data.get("jenis", ""), kode, data.get("judul", ""),
            data.get("pengarang", ""), data.get("stok_total", ""),
        )
        self._koleksi.tambah(k)
        return k

    def ubah(self, kode, data):
        """Ubah judul, pengarang, atau stok total. Isian kosong berarti tidak diubah."""
        k = self._ambil(kode)
        if str(data.get("judul", "")).strip():
            k.judul = data["judul"]
        if str(data.get("pengarang", "")).strip():
            k.pengarang = data["pengarang"]
        if str(data.get("stok_total", "")).strip():
            k.ubah_stok_total(data["stok_total"])
        self._koleksi.perbarui(k)
        return k

    def hapus(self, kode):
        """B10: koleksi dengan pinjaman aktif tidak boleh dihapus."""
        k = self._ambil(kode)
        if self._peminjaman.aktif_untuk(k.kode):
            raise DataTerpakaiError(f"Koleksi '{k.judul}' masih dipinjam, tidak dapat dihapus.")
        self._koleksi.hapus(k.kode)

    def cari(self, kata_kunci):
        """Cari pada kode, judul, atau pengarang (tanpa membedakan huruf besar/kecil)."""
        kata = str(kata_kunci).strip().lower()
        return [
            k for k in self._koleksi.muat_semua()
            if kata in k.kode.lower() or kata in k.judul.lower() or kata in k.pengarang.lower()
        ]

    def daftar(self):
        return self._koleksi.muat_semua()
