"""Pintu masuk antarmuka: login/registrasi, lalu menu sesuai role."""
from app.cli.base import MenuDasar
from app.cli.menu_admin import MenuAdmin
from app.cli.menu_pengguna import MenuPengguna
from app.cli.tampilan import baris_pilihan, kotak

MENU_PERAN = {"admin": MenuAdmin, "pengguna": MenuPengguna}

class AplikasiCLI(MenuDasar):
    def __init__(self, auth_service, koleksi_service, anggota_service, peminjaman_service, pengajuan_service):
        self._auth = auth_service
        self._layanan = (koleksi_service, anggota_service, peminjaman_service, pengajuan_service)

    def _login(self):
        akun = self._auth.login(self.baca_input("Username"), self.baca_password("Password"))
        MENU_PERAN[akun.peran()](akun, *self._layanan, self._auth).jalankan()

    def _daftar(self):
        akun = self._auth.daftar_pengguna(self.baca_input("Nama lengkap"),
                                          self.baca_input("Jenis (mahasiswa/dosen/umum)"),
                                          self.baca_input("Username"), self.baca_password("Password"))
        print(f"Pendaftaran berhasil. ID anggota Anda: {akun.id_anggota}. Silakan login.")

    def jalankan(self):
        while True:
            print("\n" + kotak("SISTEM MANAJEMEN PERPUSTAKAAN", baris_pilihan(["Login", "Daftar sebagai anggota baru"])))
            p = self.baca_input("Pilih")
            if p == "0": print("Sampai jumpa."); return
            if p == "1": self._aman(self._login)
            elif p == "2": self._aman(self._daftar)
            else: print("Pilihan tidak valid.")
