from app.models.koleksi.koleksi import JENIS_KOLEKSI, Koleksi

@JENIS_KOLEKSI.daftar
class Majalah(Koleksi):
    JENIS = "majalah"

    def durasi_pinjam(self):
        return 7

    def tarif_denda(self):
        return 5000
