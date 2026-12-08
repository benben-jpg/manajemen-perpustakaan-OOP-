from app.exceptions import DataTerpakaiError, DataTidakDitemukanError, ValidasiError
from app.models import buat_anggota
from app.repositories import Repository, RepositoryPeminjaman


class AnggotaService:
    def __init__(self, anggota_repo: Repository, peminjaman_repo: RepositoryPeminjaman,
                 akun_repo: Repository = None):
        self._anggota = anggota_repo
        self._peminjaman = peminjaman_repo
        self._akun = akun_repo  # opsional: akun login ikut dihapus bersama anggotanya

    def _ambil(self, id_anggota):
        a = self._anggota.cari(id_anggota)
        if a is None:
            raise DataTidakDitemukanError(f"Anggota dengan ID '{id_anggota}' tidak ditemukan.")
        return a

    def daftarkan(self, data):
        """data: jenis dan nama. ID dibuat otomatis, status awal aktif."""
        a = buat_anggota(
            data.get("jenis", ""), self._anggota.buat_kunci_baru("A"), data.get("nama", ""), True
        )
        self._anggota.tambah(a)
        return a

    def ubah(self, id_anggota, data):
        """Ubah nama dan/atau jenis keanggotaan. Isian kosong berarti tidak diubah."""
        a = self._ambil(id_anggota)
        nama = str(data.get("nama", "")).strip() or a.nama
        jenis = str(data.get("jenis", "")).strip().lower() or a.jenis()
        if jenis != a.jenis():
            baru = buat_anggota(jenis, a.id, nama, a.aktif)
            jumlah = len(self._peminjaman.aktif_milik(a.id))
            if jumlah > baru.batas_pinjam():
                raise ValidasiError(
                    f"Jenis tidak dapat diubah: anggota punya {jumlah} pinjaman aktif, "
                    f"batas jenis {baru.jenis()} hanya {baru.batas_pinjam()}."
                )
            a = baru
        else:
            a.nama = nama
        self._anggota.perbarui(a)
        return a

    def nonaktifkan(self, id_anggota):
        a = self._ambil(id_anggota)
        a.nonaktifkan()
        self._anggota.perbarui(a)
        return a

    def aktifkan(self, id_anggota):
        a = self._ambil(id_anggota)
        a.aktifkan()
        self._anggota.perbarui(a)
        return a

    def hapus(self, id_anggota):
        """B10: anggota dengan pinjaman aktif tidak boleh dihapus."""
        a = self._ambil(id_anggota)
        if self._peminjaman.aktif_milik(a.id):
            raise DataTerpakaiError(f"Anggota '{a.nama}' masih punya pinjaman aktif, tidak dapat dihapus.")
        self._anggota.hapus(a.id)
        if self._akun is not None and self._akun.cari(a.id) is not None:
            self._akun.hapus(a.id)

    def detail(self, id_anggota):
        """Data anggota beserta pinjaman aktifnya."""
        a = self._ambil(id_anggota)
        return {"anggota": a, "batas_pinjam": a.batas_pinjam(),
                "pinjaman_aktif": self._peminjaman.aktif_milik(a.id)}

    def daftar(self):
        return self._anggota.muat_semua()
