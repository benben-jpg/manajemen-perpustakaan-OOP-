"""Menu utama peran ADMIN: akses penuh ke koleksi, anggota, pengajuan, transaksi, laporan, dan akun."""
from app.cli.admin.akun import MenuAkun
from app.cli.admin.anggota import MenuAnggota
from app.cli.admin.koleksi import MenuKoleksi
from app.cli.admin.laporan import MenuLaporan
from app.cli.admin.pengajuan import MenuPengajuan
from app.cli.admin.transaksi import MenuTransaksi
from app.cli.dasar import Menu, baris_statistik


class MenuAdmin(Menu):
    judul = "Menu Admin"
    label_keluar = "Keluar (logout)"

    def __init__(self, terminal, tampilan, akun, koleksi_service, anggota_service,
                 peminjaman_service, akun_service, pengajuan_service):
        super().__init__(terminal, tampilan)
        self._koleksi = koleksi_service
        self._anggota = anggota_service
        self._peminjaman = peminjaman_service
        self._pengajuan = pengajuan_service
        self._menu_pengajuan = MenuPengajuan(terminal, tampilan, pengajuan_service)
        self._sub = {
            "1": ("Kelola Koleksi", MenuKoleksi(terminal, tampilan, koleksi_service)),
            "2": ("Kelola Anggota", MenuAnggota(terminal, tampilan, anggota_service, akun_service)),
            "3": ("Pengajuan Peminjaman", self._menu_pengajuan),
            "4": ("Transaksi Peminjaman", MenuTransaksi(terminal, tampilan, peminjaman_service)),
            "5": ("Laporan", MenuLaporan(terminal, tampilan, peminjaman_service)),
            "6": ("Kelola Akun", MenuAkun(terminal, tampilan, akun_service, akun)),
        }

    def opsi(self):
        menunggu = len(self._pengajuan.daftar_menunggu())
        hasil = {}
        for nomor, (label, menu) in self._sub.items():
            if menu is self._menu_pengajuan and menunggu:
                label = f"{label} ({menunggu} menunggu)"
            hasil[nomor] = (label, menu.jalankan)
        return hasil

    def ringkasan(self):
        return baris_statistik([
            ("Total Koleksi", len(self._koleksi.daftar())),
            ("Total Anggota", len(self._anggota.daftar())),
            ("Sedang Dipinjam", len(self._peminjaman.daftar_aktif())),
            ("Terlambat", len(self._peminjaman.daftar_terlambat())),
            ("Pengajuan Baru", len(self._pengajuan.daftar_menunggu())),
        ])
