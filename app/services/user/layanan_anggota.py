from app.exceptions import AksesDitolakError


class LayananAnggota:
    def __init__(self, id_anggota, koleksi_service, anggota_service, peminjaman_service,
                 pengajuan_service):
        self._id = id_anggota
        self._koleksi = koleksi_service
        self._anggota = anggota_service
        self._peminjaman = peminjaman_service
        self._pengajuan = pengajuan_service

    @property
    def id_anggota(self):
        return self._id

    # ---- katalog (boleh dilihat semua user) ----
    def daftar_koleksi(self):
        return self._koleksi.daftar()

    def cari_koleksi(self, kata_kunci):
        return self._koleksi.cari(kata_kunci)

    # ---- data diri ----
    def profil(self):
        """Anggota, batas pinjam, dan pinjaman aktif milik sendiri."""
        return self._anggota.detail(self._id)

    def riwayat(self):
        return self._peminjaman.riwayat(self._id)

    def pinjaman_aktif(self):
        return [p for p in self.riwayat() if p.aktif()]

    def pinjaman_terlambat(self):
        kunci = self._id.upper()
        return [p for p in self._peminjaman.daftar_terlambat() if p.id_anggota.upper() == kunci]

    # ---- pengajuan pinjam (disetujui admin) ----
    def ajukan(self, kode_koleksi):
        return self._pengajuan.ajukan(self._id, kode_koleksi)

    def pengajuan_saya(self):
        return self._pengajuan.daftar_anggota(self._id)

    # ---- transaksi atas nama sendiri ----
    def kembalikan(self, id_peminjaman):
        self._pastikan_milik_sendiri(id_peminjaman)
        return self._peminjaman.kembalikan(id_peminjaman)

    def perpanjang(self, id_peminjaman):
        self._pastikan_milik_sendiri(id_peminjaman)
        return self._peminjaman.perpanjang(id_peminjaman)

    def _pastikan_milik_sendiri(self, id_peminjaman):
        kunci = str(id_peminjaman).strip().upper()
        if not any(p.id.upper() == kunci for p in self.riwayat()):
            raise AksesDitolakError("Peminjaman tersebut bukan milik Anda.")
