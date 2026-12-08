from app.cli.dasar import Menu, rupiah


class MenuPinjaman(Menu):
    judul = "Pinjaman Saya"

    def __init__(self, terminal, tampilan, layanan):
        super().__init__(terminal, tampilan)
        self._layanan = layanan

    def opsi(self):
        return {
            "1": ("Ajukan peminjaman", self._ajukan),
            "2": ("Status pengajuan saya", lambda: self._tampil.pengajuan(self._layanan.pengajuan_saya())),
            "3": ("Kembalikan koleksi", self._kembalikan),
            "4": ("Perpanjang peminjaman", self._perpanjang),
            "5": ("Pinjaman yang sedang berjalan", lambda: self._tampil.peminjaman(self._layanan.pinjaman_aktif())),
            "6": ("Riwayat peminjaman saya", lambda: self._tampil.peminjaman(self._layanan.riwayat())),
        }

    def _ajukan(self):
        pg = self._layanan.ajukan(self._t.baca("Kode koleksi"))
        print(f"\n[OK] Pengajuan {pg.id} terkirim. Menunggu persetujuan admin.")

    def _kembalikan(self):
        self._tampil.peminjaman(self._layanan.pinjaman_aktif())
        p = self._layanan.kembalikan(self._t.baca("ID peminjaman yang dikembalikan"))
        print(f"\n[OK] Peminjaman {p.id} dikembalikan pada {p.tgl_kembali.isoformat()}.")
        if p.denda:
            print(f"     Terlambat {p.hari_terlambat(p.tgl_kembali)} hari. Denda: {rupiah(p.denda)}")
        else:
            print("     Tepat waktu. Denda: Rp0")

    def _perpanjang(self):
        self._tampil.peminjaman(self._layanan.pinjaman_aktif())
        p = self._layanan.perpanjang(self._t.baca("ID peminjaman yang diperpanjang"))
        print(f"\n[OK] Peminjaman {p.id} diperpanjang. Jatuh tempo baru: {p.tgl_jatuh_tempo.isoformat()}")
