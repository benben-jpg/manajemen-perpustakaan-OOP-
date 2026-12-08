from datetime import date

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
    if nilai is None:
        raise ValidasiError(f"{nama} tidak boleh kosong.")
    nilai = str(nilai).strip()
    if not nilai:
        raise ValidasiError(f"{nama} tidak boleh kosong.")
    return nilai


def parse_tanggal(nilai, nama="Tanggal"):
    try:
        return date.fromisoformat(str(nilai).strip())
    except ValueError:
        raise ValidasiError(f"{nama} harus berformat YYYY-MM-DD (contoh 2026-12-01).")
