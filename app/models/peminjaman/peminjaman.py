from datetime import date, timedelta

from app.exceptions import PerpanjanganError, ValidasiError
from app.validasi import angka, teks


class Peminjaman:
    def __init__(self, id, id_anggota, kode_koleksi, tgl_pinjam, tgl_jatuh_tempo,
                 tgl_kembali=None, sudah_diperpanjang=False, denda=0):
        if tgl_jatuh_tempo < tgl_pinjam:
            raise ValidasiError("Tanggal jatuh tempo tidak boleh sebelum tanggal pinjam.")
        if tgl_kembali is not None and tgl_kembali < tgl_pinjam:
            raise ValidasiError("Tanggal kembali tidak boleh sebelum tanggal pinjam.")
        self.__id = teks(id, "ID peminjaman")
        self.__id_anggota = teks(id_anggota, "ID anggota")
        self.__kode_koleksi = teks(kode_koleksi, "Kode koleksi")
        self.__tgl_pinjam = tgl_pinjam
        self.__tgl_jatuh_tempo = tgl_jatuh_tempo
        self.__tgl_kembali = tgl_kembali
        self.__sudah_diperpanjang = bool(sudah_diperpanjang)
        self.__denda = angka(denda, "Denda")

    id = property(lambda s: s.__id)
    id_anggota = property(lambda s: s.__id_anggota)
    kode_koleksi = property(lambda s: s.__kode_koleksi)
    tgl_pinjam = property(lambda s: s.__tgl_pinjam)
    tgl_jatuh_tempo = property(lambda s: s.__tgl_jatuh_tempo)
    tgl_kembali = property(lambda s: s.__tgl_kembali)
    sudah_diperpanjang = property(lambda s: s.__sudah_diperpanjang)
    denda = property(lambda s: s.__denda)

    @property
    def status(self):
        return "dipinjam" if self.__tgl_kembali is None else "dikembalikan"

    def aktif(self):
        return self.__tgl_kembali is None

    def hari_terlambat(self, tgl):
        return max(0, (tgl - self.__tgl_jatuh_tempo).days)

    def terlambat(self, tgl):
        return self.aktif() and self.hari_terlambat(tgl) > 0

    def perpanjang(self, tambahan_hari=7, tgl=None):     # B8
        if tambahan_hari <= 0:
            raise ValidasiError("Tambahan hari perpanjangan harus lebih dari 0.")
        tgl = tgl or date.today()
        if not self.aktif():
            raise PerpanjanganError("Peminjaman sudah dikembalikan.")
        if self.__sudah_diperpanjang:
            raise PerpanjanganError("Peminjaman sudah pernah diperpanjang.")
        if self.terlambat(tgl):
            raise PerpanjanganError("Peminjaman sudah terlambat, tidak bisa diperpanjang.")
        self.__tgl_jatuh_tempo += timedelta(days=tambahan_hari)
        self.__sudah_diperpanjang = True

    def hitung_denda(self, tgl, tarif):                  # B7
        return self.hari_terlambat(tgl) * tarif

    def selesaikan(self, tgl, tarif):
        if not self.aktif():
            raise ValidasiError("Peminjaman sudah dikembalikan.")
        if tgl < self.__tgl_pinjam:
            raise ValidasiError("Tanggal kembali tidak boleh sebelum tanggal pinjam.")
        self.__denda = self.hitung_denda(tgl, tarif)
        self.__tgl_kembali = tgl
