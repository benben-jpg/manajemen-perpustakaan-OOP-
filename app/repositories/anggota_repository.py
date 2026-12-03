"""Repository anggota."""
from app.models.anggota import buat_anggota
from app.repositories.base import CsvRepository


class AnggotaRepository(CsvRepository):
    def __init__(self, path):
        super().__init__(path, ["id", "nama", "jenis", "status"])
    def _dari_baris(self, b):
        return buat_anggota(b["jenis"], b["id"], b["nama"], b["status"] == "aktif")
    def _ke_baris(self, o):
        return {"id": o.id, "nama": o.nama, "jenis": o.jenis(), "status": "aktif" if o.aktif else "nonaktif"}

