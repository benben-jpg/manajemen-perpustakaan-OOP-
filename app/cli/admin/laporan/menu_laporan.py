from app.cli.dasar import Menu


class MenuLaporan(Menu):
    judul = "Laporan"

    def __init__(self, terminal, tampilan, peminjaman_service):
        super().__init__(terminal, tampilan)
        self._peminjaman = peminjaman_service

    def opsi(self):
        return {
            "1": ("Riwayat semua transaksi", lambda: self._tampil.peminjaman(self._peminjaman.riwayat())),
            "2": ("Riwayat per anggota", self._riwayat_anggota),
            "3": ("Peminjaman yang sedang berjalan", lambda: self._tampil.peminjaman(self._peminjaman.daftar_aktif())),
            "4": ("Peminjaman terlambat (per tanggal)", self._terlambat),
        }

    def _riwayat_anggota(self):
        self._tampil.peminjaman(self._peminjaman.riwayat(self._t.baca("ID anggota")))

    def _terlambat(self):
        self._tampil.peminjaman(self._peminjaman.daftar_terlambat(self._t.baca_tanggal()))
