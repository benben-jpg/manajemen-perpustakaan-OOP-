from app.exceptions import PengajuanError, ValidasiError
from app.validasi import teks


class Pengajuan:

    MENUNGGU, DISETUJUI, DITOLAK = "menunggu", "disetujui", "ditolak"
    DAFTAR_STATUS = (MENUNGGU, DISETUJUI, DITOLAK)

    def __init__(self, id, id_anggota, kode_koleksi, tgl_ajuan, status=MENUNGGU,
                 tgl_proses=None, id_peminjaman="", catatan=""):
        status = str(status).strip().lower()
        if status not in self.DAFTAR_STATUS:
            raise ValidasiError(f"Status pengajuan tidak dikenal: {status}")
        id_peminjaman = str(id_peminjaman or "").strip()
        if status == self.MENUNGGU and (tgl_proses is not None or id_peminjaman):
            raise ValidasiError("Pengajuan yang masih menunggu tidak boleh punya data proses.")
        if status != self.MENUNGGU and tgl_proses is None:
            raise ValidasiError("Pengajuan yang sudah diproses harus punya tanggal proses.")
        if status == self.DISETUJUI and not id_peminjaman:
            raise ValidasiError("Pengajuan yang disetujui harus terhubung ke ID peminjaman.")
        if tgl_proses is not None and tgl_proses < tgl_ajuan:
            raise ValidasiError("Tanggal proses tidak boleh sebelum tanggal pengajuan.")
        self.__id = teks(id, "ID pengajuan")
        self.__id_anggota = teks(id_anggota, "ID anggota")
        self.__kode_koleksi = teks(kode_koleksi, "Kode koleksi")
        self.__tgl_ajuan = tgl_ajuan
        self.__status = status
        self.__tgl_proses = tgl_proses
        self.__id_peminjaman = id_peminjaman
        self.__catatan = str(catatan or "").strip()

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
        self.__status = self.DISETUJUI
        self.__tgl_proses = tgl
        self.__id_peminjaman = teks(id_peminjaman, "ID peminjaman")

    def tolak(self, tgl, catatan=""):
        self.pastikan_menunggu()
        self.__status = self.DITOLAK
        self.__tgl_proses = tgl
        self.__catatan = str(catatan or "").strip()
