"""Repository peminjaman."""
from datetime import date

from app.models.peminjaman import Peminjaman
from app.repositories.base import CsvRepository


class PeminjamanRepository(CsvRepository):
    def __init__(self, path):
        super().__init__(path, ["id", "id_anggota", "kode_koleksi", "tgl_pinjam", "tgl_jatuh_tempo",
                                "tgl_kembali", "sudah_diperpanjang", "denda", "status"])
        
    def _dari_baris(self, b):
        return Peminjaman(b["id"], b["id_anggota"], b["kode_koleksi"],
                          date.fromisoformat(b["tgl_pinjam"]), date.fromisoformat(b["tgl_jatuh_tempo"]),
                          date.fromisoformat(b["tgl_kembali"]) if b["tgl_kembali"] else None,
                          b["sudah_diperpanjang"] == "1", int(b["denda"]))
    
    def _ke_baris(self, o):
        return {"id": o.id, "id_anggota": o.id_anggota, "kode_koleksi": o.kode_koleksi,
                "tgl_pinjam": o.tgl_pinjam.isoformat(), "tgl_jatuh_tempo": o.tgl_jatuh_tempo.isoformat(),
                "tgl_kembali": o.tgl_kembali.isoformat() if o.tgl_kembali else "",
                "sudah_diperpanjang": int(o.sudah_diperpanjang), "denda": o.denda, "status": o.status}
    
    def aktif_milik(self, id_anggota):
        return [p for p in self.muat_semua() if p.id_anggota == id_anggota and p.aktif()]
    
    def aktif_untuk(self, kode):
        return [p for p in self.muat_semua() if p.kode_koleksi == kode and p.aktif()]
    

