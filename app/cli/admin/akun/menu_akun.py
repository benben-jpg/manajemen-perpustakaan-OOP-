from app.cli.dasar import Menu


class MenuAkun(Menu):
    judul = "Kelola Akun"

    def __init__(self, terminal, tampilan, akun_service, akun_saya):
        super().__init__(terminal, tampilan)
        self._akun = akun_service
        self._saya = akun_saya

    def opsi(self):
        return {
            "1": ("Lihat semua akun", lambda: self._tampil.akun(self._akun.daftar())),
            "2": ("Tambah akun admin baru", self._tambah_admin),
            "3": ("Buat/atur ulang kata sandi akun anggota", self._atur_sandi_anggota),
            "4": ("Hapus akun", self._hapus),
            "5": ("Ganti kata sandi saya", self._ganti_sandi_saya),
        }

    def _tambah_admin(self):
        username = self._t.baca("Nama pengguna admin baru")
        self._akun.buat_admin(username, self._t.baca_sandi_baru())
        print(f"\n[OK] Akun admin '{username}' dibuat.")

    def _atur_sandi_anggota(self):
        id_anggota = self._t.baca("ID anggota")
        a = self._akun.atur_sandi_anggota(id_anggota, self._t.baca_sandi_baru("Kata sandi baru"))
        print(f"\n[OK] Kata sandi akun {a.username} diatur.")

    def _hapus(self):
        username = self._t.baca("Nama pengguna yang dihapus")
        if not self._t.konfirmasi(f"Hapus akun '{username}'?"):
            print("Dibatalkan.")
            return
        a = self._akun.hapus(username, self._saya.username)
        print(f"\n[OK] Akun '{a.username}' dihapus (data anggota tetap ada).")

    def _ganti_sandi_saya(self):
        lama = self._t.baca_rahasia("Kata sandi lama")
        self._akun.ganti_sandi(self._saya.username, lama, self._t.baca_sandi_baru("Kata sandi baru"))
        print("\n[OK] Kata sandi diganti.")
