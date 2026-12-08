from app.models import Pengajuan
from app.repositories.dasar import RepositoryTersimpan, isi
from app.validasi import parse_tanggal


class PengajuanRepository(RepositoryTersimpan):
    KOLOM = ["id", "id_anggota", "kode_koleksi", "tgl_ajuan", "status",
             "tgl_proses", "id_peminjaman", "catatan"]

    def _dari_baris(self, b):
        teks_proses = isi(b, "tgl_proses")
        return Pengajuan(
            isi(b, "id"), isi(b, "id_anggota"), isi(b, "kode_koleksi"),
            parse_tanggal(isi(b, "tgl_ajuan"), "Tanggal ajuan"),
            isi(b, "status"),
            parse_tanggal(teks_proses, "Tanggal proses") if teks_proses else None,
            isi(b, "id_peminjaman"), isi(b, "catatan"),
        )

    def _ke_baris(self, p):
        return {
            "id": p.id, "id_anggota": p.id_anggota, "kode_koleksi": p.kode_koleksi,
            "tgl_ajuan": p.tgl_ajuan.isoformat(), "status": p.status,
            "tgl_proses": p.tgl_proses.isoformat() if p.tgl_proses else "",
            "id_peminjaman": p.id_peminjaman, "catatan": p.catatan,
        }
