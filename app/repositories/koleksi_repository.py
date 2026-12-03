"""Repository koleksi."""
from app.models.koleksi import buat_koleksi
from app.repositories.base import CsvRepository


class KoleksiRepository(CsvRepository):
    KUNCI = "kode"
    def __init__(self, path):
        super().__init__(path, ["kode", "judul", "pengarang", "jenis", "stok_total", "stok_tersedia"])

    def _dari_baris(self, b):
        return buat_koleksi(b["jenis"], b["kode"], b["judul"], b["pengarang"], b["stok_total"], b["stok_tersedia"])
    
    def _ke_baris(self, o):
        return {"kode": o.kode, "judul": o.judul, "pengarang": o.pengarang, "jenis": o.jenis(), "stok_total": o.stok_total, "stok_tersedia": o.stok_tersedia}

