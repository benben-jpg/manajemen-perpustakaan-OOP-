"""Menu untuk role pengguna (anggota): mengajukan peminjaman dan mengurus peminjaman sendiri."""
from datetime import date

from app.cli.base import MenuDasar
from app.cli.tampilan import baris_pilihan, baris_statistik, kotak


class MenuPengguna(MenuDasar):
    def __init__(self, akun, koleksi_service, anggota_service, peminjaman_service, pengajuan_service, auth_service):
        self._akun, self._auth = akun, auth_service
        self._ks, self._as, self._ps, self._pgs = (koleksi_service, anggota_service, peminjaman_service, pengajuan_service)

    @property
    def _id_saya(self): 
        return self._akun.id_anggota

    def _ajukan(self):
        pg = self._pgs.ajukan(self._id_saya, self._id("Kode koleksi"))
        print(f"Pengajuan {pg.id} terkirim. Menunggu persetujuan admin.")

    def _menu_kembali_perpanjang(self):
        def kembali():
            id_p = self._id("ID peminjaman")
            self._ps.pastikan_milik(id_p, self._id_saya)
            p = self._ps.kembalikan(id_p)
            print(f"Dikembalikan {p.tgl_kembali}. Denda: Rp{p.denda:,}".replace(",", "."))

        def panjang():
            id_p = self._id("ID peminjaman")
            self._ps.pastikan_milik(id_p, self._id_saya)
            p = self._ps.perpanjang(id_p)
            print(f"Diperpanjang. Jatuh tempo baru {p.tgl_jatuh_tempo}.")

        self._menu("KEMBALIKAN / PERPANJANG", [("Kembalikan", kembali), ("Perpanjang", panjang)])

    def _ganti_password(self):
        self._auth.ganti_password(self._akun, self.baca_password("Password lama"), self.baca_password("Password baru"))
        print("Password diganti.")

    def _statistik(self, anggota):
        aktif = [x for x in self._ps.riwayat_anggota(self._id_saya) if x.aktif()]
        return baris_statistik([
            ("Nama", anggota.nama), ("Jenis", f"{anggota.jenis()} (batas pinjam {anggota.batas_pinjam()})"),
            ("Sedang Dipinjam", len(aktif)),
            ("Terlambat", sum(1 for x in aktif if x.terlambat(date.today()))),
            ("Pengajuan Menunggu", sum(1 for x in self._pgs.daftar_anggota(self._id_saya) if x.menunggu()))])

    def jalankan(self):
        print(f"\nMasuk sebagai {self._akun.username}")
        pilihan = baris_pilihan(["Cari koleksi", "Lihat semua koleksi", "Ajukan peminjaman",
                                 "Status pengajuan saya", "Peminjaman aktif saya",
                                 "Riwayat peminjaman saya", "Kembalikan / Perpanjang", "Ganti password"],
                                tutup="Logout")
        aksi = {"1": lambda: self._tampil_koleksi(self._ks.cari(self.baca_input("Kata kunci"))),
                "2": lambda: self._tampil_koleksi(self._ks.daftar()),
                "3": self._ajukan,
                "4": lambda: self._tampil_pengajuan(self._pgs.daftar_anggota(self._id_saya)),
                "5": lambda: self._tampil_pinjam([x for x in self._ps.riwayat_anggota(self._id_saya) if x.aktif()]),
                "6": lambda: self._tampil_pinjam(self._ps.riwayat_anggota(self._id_saya)),
                "7": self._menu_kembali_perpanjang,
                "8": self._ganti_password}
        while True:
            anggota = self._as.detail(self._id_saya)["anggota"]
            print("\n" + kotak(f"ID ANGGOTA {anggota.id}", self._statistik(anggota), pilihan))
            p = self.baca_input("Pilih")
            if p == "0": print("Anda telah logout."); return
            if p in aksi: self._aman(aksi[p])
            else: print("Pilihan tidak valid.")
