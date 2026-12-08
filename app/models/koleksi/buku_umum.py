from app.models.koleksi.koleksi import JENIS_KOLEKSI, Koleksi

@JENIS_KOLEKSI.daftar
class BukuUmum(Koleksi):
    JENIS = "umum"

    def durasi_pinjam(self):
        return 14

    def tarif_denda(self):
        return 10000
