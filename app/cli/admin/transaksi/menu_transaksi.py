from app.cli.dasar import Menu, rupiah


class MenuTransaksi(Menu):
    judul = "Transaksi Peminjaman"

    def __init__(self, terminal, tampilan, peminjaman_service):
        super().__init__(terminal, tampilan)
        self._peminjaman = peminjaman_service

    def opsi(self):
        return {
            "1": ("Pinjam koleksi", self._pinjam),
            "2": ("Kembalikan koleksi", self._kembalikan),
            "3": ("Perpanjang peminjaman", self._perpanjang),
        }

    def _pinjam(self):
        id_anggota = self._t.baca("ID anggota")
        kode = self._t.baca("Kode koleksi")
        p = self._peminjaman.pinjam(id_anggota, kode, self._t.baca_tanggal())
        print(f"\n[OK] Peminjaman {p.id} berhasil. Jatuh tempo: {p.tgl_jatuh_tempo.isoformat()}")

    def _kembalikan(self):
        self._tampil.peminjaman(self._peminjaman.daftar_aktif())
        id_peminjaman = self._t.baca("ID peminjaman yang dikembalikan")
        p = self._peminjaman.kembalikan(id_peminjaman, self._t.baca_tanggal())
        print(f"\n[OK] Peminjaman {p.id} dikembalikan pada {p.tgl_kembali.isoformat()}.")
        if p.denda:
            print(f"     Terlambat {p.hari_terlambat(p.tgl_kembali)} hari. Denda: {rupiah(p.denda)}")
        else:
            print("     Tepat waktu. Denda: Rp0")

    def _perpanjang(self):
        self._tampil.peminjaman(self._peminjaman.daftar_aktif())
        p = self._peminjaman.perpanjang(self._t.baca("ID peminjaman yang diperpanjang"))
        print(f"\n[OK] Peminjaman {p.id} diperpanjang. Jatuh tempo baru: {p.tgl_jatuh_tempo.isoformat()}")
