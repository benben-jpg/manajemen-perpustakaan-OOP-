"""Model akun login (peran admin dan user)."""
from app.models.akun.akun import DAFTAR_PERAN, PERAN_ADMIN, PERAN_USER, Akun

__all__ = ["Akun", "PERAN_ADMIN", "PERAN_USER", "DAFTAR_PERAN"]
