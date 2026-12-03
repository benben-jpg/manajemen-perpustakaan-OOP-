"""Model pengajuan peminjaman: menunggu -> disetujui / ditolak oleh admin."""
from app.exceptions import PengajuanError, ValidasiError


class Pengajuan:
    MENUNGGU, DISETUJUI, DITOLAK = "menunggu", "disetujui", "ditolak"

    def __init__(self, id, id_anggota, kode_koleksi, tgl_ajuan, status=MENUNGGU,
                 tgl_proses=None, id_peminjaman="", catatan=""):
        if status not in (self.MENUNGGU, self.DISETUJUI, self.DITOLAK):
            raise ValidasiError(f"Status pengajuan tidak dikenal: {status}")
        self.__id, self.__id_anggota, self.__kode_koleksi = id, id_anggota, kode_koleksi
        self.__tgl_ajuan, self.__status, self.__tgl_proses = tgl_ajuan, status, tgl_proses
        self.__id_peminjaman, self.__catatan = id_peminjaman, catatan

    id = property(lambda s: s.__id)
    id_anggota = property(lambda s: s.__id_anggota)
    kode_koleksi = property(lambda s: s.__kode_koleksi)
    tgl_ajuan = property(lambda s: s.__tgl_ajuan)
    status = property(lambda s: s.__status)
    tgl_proses = property(lambda s: s.__tgl_proses)
    id_peminjaman = property(lambda s: s.__id_peminjaman)
    catatan = property(lambda s: s.__catatan)

    def menunggu(self): 
        return self.__status == self.MENUNGGU

    def pastikan_menunggu(self):
        if not self.menunggu():
            raise PengajuanError(f"Pengajuan {self.__id} sudah {self.__status}.")

    def setujui(self, tgl, id_peminjaman):
        self.pastikan_menunggu()
        self.__status, self.__tgl_proses, self.__id_peminjaman = self.DISETUJUI, tgl, id_peminjaman

    def tolak(self, tgl, catatan=""):
        self.pastikan_menunggu()
        self.__status, self.__tgl_proses, self.__catatan = self.DITOLAK, tgl, catatan.strip()
