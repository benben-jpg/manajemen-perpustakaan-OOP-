from app.exceptions import (
    AksesDitolakError, AutentikasiError, DataTidakDitemukanError, ValidasiError,
)
from app.keamanan import cocok, hash_sandi, periksa_sandi
from app.models import PERAN_ADMIN, PERAN_USER, Akun
from app.repositories import Repository, RepositoryBaca

class AkunService:
    def __init__(self, akun_repo: Repository, anggota_repo: RepositoryBaca):
        self._akun = akun_repo
        self._anggota = anggota_repo

    def ada_admin(self):
        return any(a.admin() for a in self._akun.muat_semua())

    def masuk(self, username, sandi):
        """Kembalikan Akun bila username dan sandi cocok; selain itu AutentikasiError."""
        akun = self._akun.cari(str(username).strip())
        if akun is None or not cocok(sandi, akun.sandi_hash):
            raise AutentikasiError("Nama pengguna atau kata sandi salah.")
        return akun

    @staticmethod
    def _periksa_username(nilai):
        username = str(nilai).strip()
        if len(username) < 3 or any(c.isspace() for c in username):
            raise ValidasiError("Nama pengguna minimal 3 karakter tanpa spasi.")
        return username

    def buat_admin(self, username, sandi):
        username = self._periksa_username(username)
        if self._anggota.cari(username) is not None:
            raise ValidasiError(f"'{username}' sudah dipakai sebagai ID anggota.")
        akun = Akun(username, hash_sandi(periksa_sandi(sandi)), PERAN_ADMIN)
        self._akun.tambah(akun)
        return akun

    def atur_sandi_anggota(self, id_anggota, sandi):
        """Buat akun user untuk anggota, atau atur ulang sandinya bila akun sudah ada."""
        anggota = self._anggota.cari(id_anggota)
        if anggota is None:
            raise DataTidakDitemukanError(f"Anggota dengan ID '{id_anggota}' tidak ditemukan.")
        baru = hash_sandi(periksa_sandi(sandi))
        akun = self._akun.cari(anggota.id)
        if akun is None:
            akun = Akun(anggota.id, baru, PERAN_USER, anggota.id)
            self._akun.tambah(akun)
        else:
            akun.ubah_sandi_hash(baru)
            self._akun.perbarui(akun)
        return akun

    def ganti_sandi(self, username, sandi_lama, sandi_baru):
        """Ganti sandi sendiri; sandi lama harus benar."""
        akun = self.masuk(username, sandi_lama)
        akun.ubah_sandi_hash(hash_sandi(periksa_sandi(sandi_baru)))
        self._akun.perbarui(akun)
        return akun

    def daftar(self):
        return sorted(self._akun.muat_semua(), key=lambda a: (not a.admin(), a.username.upper()))

    def hapus(self, username, oleh):
        """Hapus akun login. Tidak boleh akun sendiri dan tidak boleh admin terakhir."""
        akun = self._akun.cari(str(username).strip())
        if akun is None:
            raise DataTidakDitemukanError(f"Akun '{username}' tidak ditemukan.")
        if akun.username.upper() == str(oleh).strip().upper():
            raise AksesDitolakError("Tidak bisa menghapus akun yang sedang dipakai.")
        if akun.admin() and sum(1 for a in self._akun.muat_semua() if a.admin()) <= 1:
            raise AksesDitolakError("Admin terakhir tidak boleh dihapus.")
        self._akun.hapus(akun.username)
        return akun
