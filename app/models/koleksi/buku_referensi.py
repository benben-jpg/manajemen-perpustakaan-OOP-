from app.models.koleksi.koleksi import JENIS_KOLEKSI, Koleksi

@JENIS_KOLEKSI.daftar
class BukuReferensi(Koleksi):
    JENIS = "referensi"

    def durasi_pinjam(self):
        return 3

    def tarif_denda(self):
        return 15000
