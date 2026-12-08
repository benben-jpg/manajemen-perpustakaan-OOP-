from app.cli.dasar import Menu


class MenuPengajuan(Menu):
    judul = "Pengajuan Peminjaman"

    def __init__(self, terminal, tampilan, pengajuan_service):
        super().__init__(terminal, tampilan)
        self._pengajuan = pengajuan_service

    def opsi(self):
        return {
            "1": ("Lihat pengajuan yang menunggu", lambda: self._tampil.pengajuan(self._pengajuan.daftar_menunggu())),
            "2": ("Setujui pengajuan (ACC)", self._setujui),
            "3": ("Tolak pengajuan", self._tolak),
            "4": ("Lihat semua pengajuan", lambda: self._tampil.pengajuan(self._pengajuan.daftar())),
        }

    def ringkasan(self):
        return [f"Menunggu persetujuan : {len(self._pengajuan.daftar_menunggu())} pengajuan"]

    def _setujui(self):
        self._tampil.pengajuan(self._pengajuan.daftar_menunggu())
        id_pengajuan = self._t.baca("ID pengajuan yang disetujui")
        pg = self._pengajuan.setujui(id_pengajuan, self._t.baca_tanggal())
        print(f"\n[OK] Pengajuan {pg.id} disetujui. Peminjaman {pg.id_peminjaman} dibuat.")

    def _tolak(self):
        self._tampil.pengajuan(self._pengajuan.daftar_menunggu())
        id_pengajuan = self._t.baca("ID pengajuan yang ditolak")
        pg = self._pengajuan.tolak(id_pengajuan, self._t.baca("Alasan penolakan (boleh kosong)"))
        print(f"\n[OK] Pengajuan {pg.id} ditolak.")
