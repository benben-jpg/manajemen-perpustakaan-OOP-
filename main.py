"""Titik masuk aplikasi perpustakaan. Jalankan: python main.py"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True  


from app.cli.aplikasi import AplikasiCLI
from app.models.akun import Admin, hash_password
from app.repositories.akun_repository import AkunRepository
from app.repositories.anggota_repository import AnggotaRepository
from app.repositories.koleksi_repository import KoleksiRepository
from app.repositories.peminjaman_repository import PeminjamanRepository
from app.repositories.pengajuan_repository import PengajuanRepository
from app.services.anggota_service import AnggotaService
from app.services.auth_service import AuthService
from app.services.koleksi_service import KoleksiService
from app.services.peminjaman_service import PeminjamanService
from app.services.pengajuan_service import PengajuanService


DATA = Path(__file__).resolve().parent / "data"


def isi_akun_awal(akr):
    """Jika akun.csv masih kosong, buat satu akun admin awal (admin / admin123)."""
    if not akr.muat_semua():
        akr.simpan(Admin("admin", hash_password("admin123")))


def main():
    kr = KoleksiRepository(DATA / "koleksi.csv")
    ar = AnggotaRepository(DATA / "anggota.csv")
    pr = PeminjamanRepository(DATA / "peminjaman.csv")
    akr = AkunRepository(DATA / "akun.csv")
    pgr = PengajuanRepository(DATA / "pengajuan.csv")
    isi_akun_awal(akr)
    anggota_service = AnggotaService(ar, pr)
    peminjaman_service = PeminjamanService(pr, kr, ar)
    AplikasiCLI(AuthService(akr, ar, anggota_service), KoleksiService(kr, pr), anggota_service,
                peminjaman_service, PengajuanService(pgr, peminjaman_service, kr, ar)).jalankan()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAplikasi ditutup.")