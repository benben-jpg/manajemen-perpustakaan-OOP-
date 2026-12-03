"""Fungsi validasi input dasar."""
from app.exceptions import ValidasiError


def angka(nilai, nama):
    try:
        n = int(nilai)
    except (TypeError, ValueError):
        raise ValidasiError(f"{nama} harus berupa bilangan bulat.")
    if n < 0:
        raise ValidasiError(f"{nama} tidak boleh negatif.")
    return n


def teks(nilai, nama):
    nilai = str(nilai).strip()
    if not nilai:
        raise ValidasiError(f"{nama} tidak boleh kosong.")
    return nilai

