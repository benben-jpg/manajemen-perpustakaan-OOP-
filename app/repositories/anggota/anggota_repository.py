from app.exceptions import ValidasiError
from app.models import buat_anggota
from app.repositories.dasar import RepositoryTersimpan, isi


class AnggotaRepository(RepositoryTersimpan):
    KOLOM = ["id", "nama", "jenis", "status"]

    def _dari_baris(self, b):
        status = isi(b, "status").lower()
        if status not in ("aktif", "nonaktif"):
            raise ValidasiError("Kolom status harus 'aktif' atau 'nonaktif'.")
        return buat_anggota(isi(b, "jenis"), isi(b, "id"), isi(b, "nama"), status == "aktif")

    def _ke_baris(self, a):
        return {"id": a.id, "nama": a.nama, "jenis": a.jenis(), "status": "aktif" if a.aktif else "nonaktif"}
