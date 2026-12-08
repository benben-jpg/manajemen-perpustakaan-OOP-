from app.models import buat_koleksi
from app.repositories.dasar import RepositoryTersimpan, isi

class KoleksiRepository(RepositoryTersimpan):
    KOLOM = ["kode", "judul", "pengarang", "jenis", "stok_total", "stok_tersedia"]

    def _dari_baris(self, b):
        return buat_koleksi(
            isi(b, "jenis"), isi(b, "kode"), isi(b, "judul"), isi(b, "pengarang"),
            isi(b, "stok_total"), isi(b, "stok_tersedia"),
        )

    def _ke_baris(self, k):
        return {
            "kode": k.kode, "judul": k.judul, "pengarang": k.pengarang, "jenis": k.jenis(),
            "stok_total": k.stok_total, "stok_tersedia": k.stok_tersedia,
        }
