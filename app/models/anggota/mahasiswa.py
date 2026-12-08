from app.models.anggota.anggota import JENIS_ANGGOTA, Anggota

@JENIS_ANGGOTA.daftar
class Mahasiswa(Anggota):
    JENIS = "mahasiswa"

    def batas_pinjam(self):
        return 3
