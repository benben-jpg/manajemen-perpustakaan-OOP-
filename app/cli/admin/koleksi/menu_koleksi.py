from app.cli.dasar import Menu


class MenuKoleksi(Menu):
    judul = "Kelola Koleksi"

    def __init__(self, terminal, tampilan, koleksi_service):
        super().__init__(terminal, tampilan)
        self._koleksi = koleksi_service

    def opsi(self):
        return {
            "1": ("Lihat semua koleksi", lambda: self._tampil.koleksi(self._koleksi.daftar())),
            "2": ("Cari koleksi", self._cari),
            "3": ("Tambah koleksi", self._tambah),
            "4": ("Ubah koleksi", self._ubah),
            "5": ("Hapus koleksi", self._hapus),
        }

    def _cari(self):
        self._tampil.koleksi(self._koleksi.cari(self._t.baca("Kata kunci (kode/judul/pengarang)")))

    def _tambah(self):
        k = self._koleksi.tambah({
            "jenis": self._t.baca("Jenis (umum/majalah/referensi)"),
            "kode": self._t.baca("Kode (kosong = otomatis)"),
            "judul": self._t.baca("Judul"),
            "pengarang": self._t.baca("Pengarang/penerbit"),
            "stok_total": self._t.baca("Stok total"),
        })
        print(f"\n[OK] Koleksi ditambahkan: [{k.kode}] {k.judul} ({k.jenis()})")

    def _ubah(self):
        kode = self._t.baca("Kode koleksi yang diubah")
        print("Kosongkan isian bila tidak ingin diubah.")
        k = self._koleksi.ubah(kode, {
            "judul": self._t.baca("Judul baru"),
            "pengarang": self._t.baca("Pengarang/penerbit baru"),
            "stok_total": self._t.baca("Stok total baru"),
        })
        print(f"\n[OK] Koleksi diperbarui: [{k.kode}] {k.judul} | stok {k.stok_tersedia}/{k.stok_total}")

    def _hapus(self):
        kode = self._t.baca("Kode koleksi yang dihapus")
        if not self._t.konfirmasi(f"Hapus koleksi '{kode}'?"):
            print("Dibatalkan.")
            return
        self._koleksi.hapus(kode)
        print("\n[OK] Koleksi dihapus.")
