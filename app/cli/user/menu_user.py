from app.cli.dasar import Menu, baris_statistik
from app.cli.user.katalog import MenuKatalog
from app.cli.user.pinjaman import MenuPinjaman
from app.cli.user.profil import MenuProfil


class MenuUser(Menu):
    judul = "Menu Anggota"
    label_keluar = "Keluar (logout)"

    def __init__(self, terminal, tampilan, akun, layanan, akun_service):
        super().__init__(terminal, tampilan)
        self._layanan = layanan
        self._sub = {
            "1": ("Katalog Koleksi", MenuKatalog(terminal, tampilan, layanan)),
            "2": ("Pinjaman Saya", MenuPinjaman(terminal, tampilan, layanan)),
            "3": ("Profil Saya", MenuProfil(terminal, tampilan, layanan, akun_service, akun)),
        }

    def opsi(self):
        return {nomor: (label, menu.jalankan) for nomor, (label, menu) in self._sub.items()}

    def ringkasan(self):
        d = self._layanan.profil()
        a = d["anggota"]
        menunggu = sum(1 for p in self._layanan.pengajuan_saya() if p.menunggu())
        return baris_statistik([
            ("Nama", f"{a.nama} ({a.id})"),
            ("Jenis", f"{a.jenis()} (batas pinjam {d['batas_pinjam']})"),
            ("Sedang Dipinjam", len(d["pinjaman_aktif"])),
            ("Terlambat", len(self._layanan.pinjaman_terlambat())),
            ("Pengajuan Menunggu", menunggu),
        ])
