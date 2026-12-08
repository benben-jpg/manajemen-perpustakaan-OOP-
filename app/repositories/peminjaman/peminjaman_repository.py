from app.exceptions import ValidasiError
from app.models import Peminjaman
from app.repositories.dasar import RepositoryTersimpan, isi
from app.repositories.kontrak import RepositoryPeminjaman
from app.validasi import angka, parse_tanggal


class PeminjamanRepository(RepositoryTersimpan, RepositoryPeminjaman):
    KOLOM = [
        "id", "id_anggota", "kode_koleksi", "tgl_pinjam", "tgl_jatuh_tempo",
        "tgl_kembali", "sudah_diperpanjang", "denda", "status",
    ]

    def _dari_baris(self, b):
        teks_kembali = isi(b, "tgl_kembali")
        tgl_kembali = parse_tanggal(teks_kembali, "Tanggal kembali") if teks_kembali else None
        if isi(b, "sudah_diperpanjang") not in ("0", "1"):
            raise ValidasiError("Kolom sudah_diperpanjang harus 0 atau 1.")
        # Status pada model diturunkan dari tgl_kembali, jadi harus sesuai dengan isi CSV.
        status = isi(b, "status").lower()
        if status != ("dipinjam" if tgl_kembali is None else "dikembalikan"):
            raise ValidasiError("Kolom status tidak sesuai dengan tgl_kembali.")
        return Peminjaman(
            isi(b, "id"), isi(b, "id_anggota"), isi(b, "kode_koleksi"),
            parse_tanggal(isi(b, "tgl_pinjam"), "Tanggal pinjam"),
            parse_tanggal(isi(b, "tgl_jatuh_tempo"), "Tanggal jatuh tempo"),
            tgl_kembali,
            isi(b, "sudah_diperpanjang") == "1",
            angka(isi(b, "denda"), "Denda"),
        )

    def _ke_baris(self, p):
        return {
            "id": p.id, "id_anggota": p.id_anggota, "kode_koleksi": p.kode_koleksi,
            "tgl_pinjam": p.tgl_pinjam.isoformat(),
            "tgl_jatuh_tempo": p.tgl_jatuh_tempo.isoformat(),
            "tgl_kembali": p.tgl_kembali.isoformat() if p.tgl_kembali else "",
            "sudah_diperpanjang": 1 if p.sudah_diperpanjang else 0,
            "denda": p.denda, "status": p.status,
        }

    def aktif_milik(self, id_anggota):
        id_anggota = str(id_anggota).strip().upper()
        return [p for p in self.muat_semua() if p.aktif() and p.id_anggota.upper() == id_anggota]

    def aktif_untuk(self, kode):
        kode = str(kode).strip().upper()
        return [p for p in self.muat_semua() if p.aktif() and p.kode_koleksi.upper() == kode]
