"""Proses bisnis anggota."""
from app.exceptions import DataTerpakaiError
from app.models.anggota import buat_anggota


class AnggotaService:
    def __init__(self, anggota_repo, peminjaman_repo):
        self._anggota, self._pinjam = anggota_repo, peminjaman_repo

    def daftarkan(self, data):
        a = buat_anggota(data["jenis"], self._anggota.nomor_berikut("A"), data["nama"])
        self._anggota.simpan(a)
        return a

    def ubah(self, id, data):
        a = self._anggota.ambil(id)
        if data.get("jenis") and data["jenis"].lower() != a.jenis():
            a = buat_anggota(data["jenis"], a.id, data.get("nama") or a.nama, a.aktif)
        elif data.get("nama"):
            a.nama = data["nama"]
        self._anggota.simpan(a)
        return a

    def nonaktifkan(self, id):
        a = self._anggota.ambil(id); a.nonaktifkan(); self._anggota.simpan(a)

    def aktifkan(self, id):
        a = self._anggota.ambil(id); a.aktifkan(); self._anggota.simpan(a)

    def hapus(self, id):
        self._anggota.ambil(id)
        if self._pinjam.aktif_milik(id):                         
            raise DataTerpakaiError("Anggota masih memiliki pinjaman aktif.")
        self._anggota.hapus(id)

    def detail(self, id):
        return {"anggota": self._anggota.ambil(id), "pinjaman_aktif": self._pinjam.aktif_milik(id)}

    def daftar(self): 
        return self._anggota.muat_semua()

