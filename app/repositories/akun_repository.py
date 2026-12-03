"""Repository akun login."""
from app.models.akun import buat_akun
from app.repositories.base import CsvRepository


class AkunRepository(CsvRepository):
    KUNCI = "username"

    def __init__(self, path):
        super().__init__(path, ["username", "password", "peran", "id_anggota"])

    def _dari_baris(self, b):
        return buat_akun(b["peran"], b["username"], b["password"], b["id_anggota"])

    def _ke_baris(self, o):
        return {"username": o.username, "password": o.password_hash, "peran": o.peran(), "id_anggota": o.id_anggota}
