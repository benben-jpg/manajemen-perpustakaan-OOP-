"""Proses bisnis autentikasi dan pengelolaan akun."""
from app.exceptions import AksesDitolakError, AutentikasiError, ValidasiError
from app.models.akun import Admin, Pengguna, hash_password, validasi_password


class AuthService:
    def __init__(self, akun_repo, anggota_repo, anggota_service):
        self._akun, self._anggota, self._anggota_service = akun_repo, anggota_repo, anggota_service

    @staticmethod
    def _username(nilai):
        u = str(nilai).strip().lower()
        if len(u) < 3 or " " in u:
            raise ValidasiError("Username minimal 3 karakter tanpa spasi.")
        return u

    def _pastikan_bebas(self, username):
        if self._akun.cari(username):
            raise ValidasiError(f"Username '{username}' sudah dipakai.")

    def login(self, username, password):
        akun = self._akun.cari(str(username).strip().lower())
        if akun is None or not akun.cek_password(password):
            raise AutentikasiError("Username atau password salah.")
        if akun.peran() == "pengguna" and self._anggota.cari(akun.id_anggota) is None:
            raise AutentikasiError("Data anggota untuk akun ini sudah tidak ada.")
        return akun

    def daftar_pengguna(self, nama, jenis, username, password):
        """Registrasi mandiri: membuat anggota baru sekaligus akunnya."""
        username = self._username(username)
        validasi_password(password)
        self._pastikan_bebas(username)
        anggota = self._anggota_service.daftarkan({"nama": nama, "jenis": jenis})
        akun = Pengguna(username, hash_password(password), anggota.id)
        self._akun.simpan(akun)
        return akun

    def buat_akun_anggota(self, id_anggota, username, password):
        """Admin membuatkan akun login untuk anggota yang sudah terdaftar."""
        anggota = self._anggota.ambil(id_anggota)
        username = self._username(username)
        validasi_password(password)
        self._pastikan_bebas(username)
        if any(a.id_anggota == anggota.id for a in self._akun.muat_semua()):
            raise ValidasiError(f"Anggota {anggota.id} sudah punya akun.")
        akun = Pengguna(username, hash_password(password), anggota.id)
        self._akun.simpan(akun)
        return akun

    def tambah_admin(self, username, password):
        username = self._username(username)
        validasi_password(password)
        self._pastikan_bebas(username)
        akun = Admin(username, hash_password(password))
        self._akun.simpan(akun)
        return akun

    def hapus(self, username, oleh):
        username = self._username(username)
        if username == oleh:
            raise AksesDitolakError("Tidak bisa menghapus akun yang sedang dipakai.")
        self._akun.ambil(username)
        self._akun.hapus(username)

    def ganti_password(self, akun, lama, baru):
        if not akun.cek_password(lama):
            raise AutentikasiError("Password lama salah.")
        akun.ganti_password(baru)
        self._akun.simpan(akun)

    def daftar(self): 
        return self._akun.muat_semua()
