from app.cli.dasar import Menu


class MenuKatalog(Menu):
    judul = "Katalog Koleksi"

    def __init__(self, terminal, tampilan, layanan):
        super().__init__(terminal, tampilan)
        self._layanan = layanan

    def opsi(self):
        return {
            "1": ("Lihat semua koleksi", lambda: self._tampil.koleksi(self._layanan.daftar_koleksi())),
            "2": ("Cari koleksi", self._cari),
        }

    def _cari(self):
        self._tampil.koleksi(self._layanan.cari_koleksi(self._t.baca("Kata kunci (kode/judul/pengarang)")))
