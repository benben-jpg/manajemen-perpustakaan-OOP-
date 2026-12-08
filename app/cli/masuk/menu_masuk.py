from app.exceptions import PerpustakaanError


class MenuMasuk:
    def __init__(self, terminal, akun_service, registrasi_service):
        self._t = terminal
        self._akun = akun_service
        self._registrasi = registrasi_service

    def jalankan(self):
        """Kembalikan Akun yang berhasil masuk, atau None bila pengguna memilih keluar."""
        if not self._akun.ada_admin():
            self._buat_admin_pertama()
        while True:
            self._t.tampilkan_kotak(
                "Sistem Manajemen Perpustakaan",
                ["1. Masuk", "2. Daftar sebagai anggota baru", "0. Keluar aplikasi"],
            )
            pilihan = self._t.baca("Pilih menu")
            if pilihan == "0":
                return None
            if pilihan == "1":
                akun = self._masuk()
                if akun is not None:
                    return akun
            elif pilihan == "2":
                self._daftar()
            else:
                print("[GAGAL] Pilihan tidak valid.")

    def _masuk(self):
        try:
            username = self._t.baca("Nama pengguna (admin / ID anggota)")
            akun = self._akun.masuk(username, self._t.baca_rahasia("Kata sandi"))
        except PerpustakaanError as e:
            print(f"\n[GAGAL] {e}")
            return None
        print(f"\n[OK] Masuk sebagai {akun.peran}: {akun.username}")
        return akun

    def _daftar(self):
        self._t.aman(self._daftar_mandiri)

    def _daftar_mandiri(self):
        nama = self._t.baca("Nama lengkap")
        jenis = self._t.baca("Jenis (mahasiswa/dosen/umum)")
        a = self._registrasi.daftar(nama, jenis, self._t.baca_sandi_baru())
        print(f"\n[OK] Pendaftaran berhasil. ID anggota Anda: {a.id}")
        print(f"     Gunakan ID tersebut sebagai nama pengguna untuk masuk.")

    def _buat_admin_pertama(self):
        print("\nBelum ada akun admin. Buat admin pertama.")
        while True:
            try:
                username = self._t.baca("Nama pengguna admin")
                self._akun.buat_admin(username, self._t.baca_sandi_baru())
                print(f"\n[OK] Akun admin '{username}' dibuat.")
                return
            except PerpustakaanError as e:
                print(f"\n[GAGAL] {e}")
