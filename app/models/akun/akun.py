from app.exceptions import ValidasiError
from app.validasi import teks

PERAN_ADMIN = "admin"
PERAN_USER = "user"
DAFTAR_PERAN = (PERAN_ADMIN, PERAN_USER)


class Akun:
    def __init__(self, username, sandi_hash, peran, id_anggota=""):
        peran = str(peran).strip().lower()
        if peran not in DAFTAR_PERAN:
            raise ValidasiError("Peran harus: " + ", ".join(DAFTAR_PERAN))
        id_anggota = str(id_anggota or "").strip()
        if peran == PERAN_USER and not id_anggota:
            raise ValidasiError("Akun user harus terhubung ke ID anggota.")
        if peran == PERAN_ADMIN and id_anggota:
            raise ValidasiError("Akun admin tidak boleh terhubung ke anggota.")
        self.__username = teks(username, "Nama pengguna")
        self.__sandi_hash = teks(sandi_hash, "Kata sandi")
        self.__peran = peran
        self.__id_anggota = id_anggota

    username = property(lambda s: s.__username)
    sandi_hash = property(lambda s: s.__sandi_hash)
    peran = property(lambda s: s.__peran)
    id_anggota = property(lambda s: s.__id_anggota)

    def admin(self):
        return self.__peran == PERAN_ADMIN

    def user(self):
        return self.__peran == PERAN_USER

    def ubah_sandi_hash(self, baru):
        self.__sandi_hash = teks(baru, "Kata sandi")
