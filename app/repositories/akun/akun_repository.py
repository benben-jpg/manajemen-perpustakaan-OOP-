from app.models import Akun
from app.repositories.dasar import RepositoryTersimpan, isi


class AkunRepository(RepositoryTersimpan):
    KOLOM = ["username", "sandi", "peran", "id_anggota"]

    def _dari_baris(self, b):
        return Akun(isi(b, "username"), isi(b, "sandi"), isi(b, "peran"), isi(b, "id_anggota"))

    def _ke_baris(self, a):
        return {"username": a.username, "sandi": a.sandi_hash, "peran": a.peran, "id_anggota": a.id_anggota}
