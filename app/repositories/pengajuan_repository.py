"""Repository pengajuan peminjaman."""
from datetime import date

from app.models.pengajuan import Pengajuan
from app.repositories.base import CsvRepository


class PengajuanRepository(CsvRepository):
    def __init__(self, path):
        super().__init__(path, ["id", "id_anggota", "kode_koleksi", "tgl_ajuan", "status", "tgl_proses", "id_peminjaman", "catatan"])

    def _dari_baris(self, b):
        return Pengajuan(b["id"], b["id_anggota"], b["kode_koleksi"], date.fromisoformat(b["tgl_ajuan"]),
                         b["status"], date.fromisoformat(b["tgl_proses"]) if b["tgl_proses"] else None,
                         b["id_peminjaman"], b["catatan"])

    def _ke_baris(self, o):
        return {"id": o.id, "id_anggota": o.id_anggota, "kode_koleksi": o.kode_koleksi,
                "tgl_ajuan": o.tgl_ajuan.isoformat(), "status": o.status,
                "tgl_proses": o.tgl_proses.isoformat() if o.tgl_proses else "",
                "id_peminjaman": o.id_peminjaman, "catatan": o.catatan}
