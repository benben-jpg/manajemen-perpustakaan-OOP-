from app.models.anggota.anggota import JENIS_ANGGOTA, Anggota

@JENIS_ANGGOTA.daftar
class Dosen(Anggota):
    JENIS = "dosen"

    def batas_pinjam(self):
        return 5
