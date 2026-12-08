from app.keamanan import periksa_sandi


class RegistrasiService:
    """Pendaftaran mandiri: membuat anggota baru sekaligus akun loginnya (username = ID anggota)."""

    def __init__(self, anggota_service, akun_service):
        self._anggota = anggota_service
        self._akun = akun_service

    def daftar(self, nama, jenis, sandi):
        periksa_sandi(sandi)  # tolak sandi lemah sebelum anggota sempat dibuat
        anggota = self._anggota.daftarkan({"nama": nama, "jenis": jenis})
        try:
            self._akun.atur_sandi_anggota(anggota.id, sandi)
        except Exception:
            self._anggota.hapus(anggota.id)  # batalkan agar tidak ada anggota tanpa akun
            raise
        return anggota
