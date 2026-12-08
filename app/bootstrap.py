from datetime import date
from pathlib import Path

from app.cli import MenuCLI
from app.cli.admin import MenuAdmin
from app.cli.dasar import Tampilan, Terminal
from app.cli.masuk import MenuMasuk
from app.cli.user import MenuUser
from app.repositories import (
    AkunRepository, AnggotaRepository, KoleksiRepository, PeminjamanRepository, PengajuanRepository,
)
from app.services import (
    AkunService, AnggotaService, KoleksiService, LayananAnggota, PeminjamanService,
    PengajuanService, RegistrasiService,
)


def bangun_aplikasi(folder_data, hari_ini=date.today):
    folder = Path(folder_data)
    koleksi_repo = KoleksiRepository(folder / "koleksi.csv")
    anggota_repo = AnggotaRepository(folder / "anggota.csv")
    peminjaman_repo = PeminjamanRepository(folder / "peminjaman.csv")
    akun_repo = AkunRepository(folder / "akun.csv")
    pengajuan_repo = PengajuanRepository(folder / "pengajuan.csv")

    koleksi_service = KoleksiService(koleksi_repo, peminjaman_repo)
    anggota_service = AnggotaService(anggota_repo, peminjaman_repo, akun_repo)
    peminjaman_service = PeminjamanService(peminjaman_repo, koleksi_repo, anggota_repo, hari_ini)
    akun_service = AkunService(akun_repo, anggota_repo)
    pengajuan_service = PengajuanService(pengajuan_repo, peminjaman_service, koleksi_repo,
                                         anggota_repo, hari_ini)
    registrasi_service = RegistrasiService(anggota_service, akun_service)

    terminal = Terminal()
    tampilan_admin = Tampilan(koleksi_service, anggota_service, hari_ini)
    tampilan_user = Tampilan(koleksi_service, hari_ini=hari_ini)

    def menu_admin(akun):
        return MenuAdmin(terminal, tampilan_admin, akun, koleksi_service, anggota_service,
                         peminjaman_service, akun_service, pengajuan_service)

    def menu_user(akun):
        layanan = LayananAnggota(akun.id_anggota, koleksi_service, anggota_service,
                                 peminjaman_service, pengajuan_service)
        return MenuUser(terminal, tampilan_user, akun, layanan, akun_service)

    return MenuCLI(MenuMasuk(terminal, akun_service, registrasi_service), menu_admin, menu_user, terminal)
