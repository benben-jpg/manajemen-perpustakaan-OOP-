import hashlib
import hmac
import secrets

from app.exceptions import ValidasiError

ALGORITMA = "pbkdf2_sha256"
ITERASI = 120_000
PANJANG_MINIMAL = 6


def periksa_sandi(sandi):
    if sandi is None or len(sandi) < PANJANG_MINIMAL:
        raise ValidasiError(f"Kata sandi minimal {PANJANG_MINIMAL} karakter.")
    return sandi


def _hitung(sandi, salt_hex, iterasi):
    return hashlib.pbkdf2_hmac("sha256", sandi.encode("utf-8"), bytes.fromhex(salt_hex), iterasi).hex()


def hash_sandi(sandi):
    salt = secrets.token_hex(16)
    return f"{ALGORITMA}${ITERASI}${salt}${_hitung(sandi, salt, ITERASI)}"


def cocok(sandi, tersimpan):
    try:
        algoritma, iterasi, salt, hasil = str(tersimpan).split("$")
        if algoritma != ALGORITMA:
            return False
        return hmac.compare_digest(_hitung(sandi, salt, int(iterasi)), hasil)
    except (ValueError, TypeError):
        return False
