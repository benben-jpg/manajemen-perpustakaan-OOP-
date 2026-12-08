from app.models.anggota.anggota import JENIS_ANGGOTA, Anggota

@JENIS_ANGGOTA.daftar
class Umum(Anggota):
    JENIS = "umum"

    def batas_pinjam(self):
        return 2
