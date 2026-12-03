"""Model akun login: Admin dan Pengguna (anggota)."""
import hashlib
import hmac
import os
from abc import ABC, abstractmethod

from app.exceptions import ValidasiError
from app.models.validasi import teks

MIN_PASSWORD = 6


def hash_password(password, salt=None):
    """Hasilkan 'salt$hash' (PBKDF2-SHA256). Password asli tidak pernah disimpan."""
    salt = salt or os.urandom(16).hex()
    h = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100_000).hex()
    return f"{salt}${h}"


def cocok_password(password, tersimpan):
    salt = tersimpan.partition("$")[0]
    return hmac.compare_digest(hash_password(password, salt), tersimpan)


def validasi_password(password):
    if len(password) < MIN_PASSWORD:
        raise ValidasiError(f"Password minimal {MIN_PASSWORD} karakter.")
    return password


class Akun(ABC):
    def __init__(self, username, password_hash, id_anggota=""):
        self.__username = teks(username, "Username")
        self.__password_hash = teks(password_hash, "Password")
        self.__id_anggota = str(id_anggota).strip()

    username = property(lambda s: s.__username)
    password_hash = property(lambda s: s.__password_hash)
    id_anggota = property(lambda s: s.__id_anggota)

    @abstractmethod
    def peran(self): 
        ...

    def cek_password(self, password):
        return cocok_password(password, self.__password_hash)

    def ganti_password(self, baru):
        self.__password_hash = hash_password(validasi_password(baru))


class Admin(Akun):
    def peran(self): 
        return "admin"


class Pengguna(Akun):
    def __init__(self, username, password_hash, id_anggota):
        super().__init__(username, password_hash, id_anggota)
        if not self.id_anggota:
            raise ValidasiError("Akun pengguna harus terhubung ke anggota.")

    def peran(self): 
        return "pengguna"


JENIS_AKUN = {"admin": Admin, "pengguna": Pengguna}


def buat_akun(peran, username, password_hash, id_anggota=""):
    peran = str(peran).strip().lower()
    if peran not in JENIS_AKUN:
        raise ValidasiError("Peran harus: " + ", ".join(JENIS_AKUN))
    if peran == "admin":
        return Admin(username, password_hash)
    return Pengguna(username, password_hash, id_anggota)
