"""Proses bisnis koleksi."""
from app.exceptions import DataTerpakaiError, ValidasiError
from app.models.koleksi import buat_koleksi
from app.models.validasi import teks


class KoleksiService:
    def __init__(self, koleksi_repo, peminjaman_repo):
        self._koleksi, self._pinjam = koleksi_repo, peminjaman_repo

    def tambah(self, data):
        kode = teks(data["kode"], "Kode").upper()
        if self._koleksi.cari(kode):
            raise ValidasiError(f"Kode {kode} sudah dipakai.")
        k = buat_koleksi(data["jenis"], kode, data["judul"], data["pengarang"], data["stok_total"])
        self._koleksi.simpan(k)
        return k

    def ubah(self, kode, data):
        k = self._koleksi.ambil(kode)
        if data.get("judul"): k.judul = data["judul"]
        if data.get("pengarang"): k.pengarang = data["pengarang"]
        if data.get("stok_total") not in (None, ""): k.ubah_stok_total(data["stok_total"])
        self._koleksi.simpan(k)
        return k

    def hapus(self, kode):
        self._koleksi.ambil(kode)
        if self._pinjam.aktif_untuk(kode):                      
            raise DataTerpakaiError("Koleksi masih memiliki pinjaman aktif.")
        self._koleksi.hapus(kode)

    def cari(self, kata_kunci):
        q = kata_kunci.lower()
        return [k for k in self._koleksi.muat_semua()
                if q in k.kode.lower() or q in k.judul.lower() or q in k.pengarang.lower()]

    def daftar(self): 
        return self._koleksi.muat_semua()

