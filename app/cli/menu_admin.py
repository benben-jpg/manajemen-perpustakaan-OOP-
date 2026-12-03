"""Menu untuk role admin: akses penuh + kelola akun."""
from app.cli.base import MenuDasar
from app.cli.tampilan import baris_pilihan, baris_statistik, kotak


class MenuAdmin(MenuDasar):
    def __init__(self, akun, koleksi_service, anggota_service, peminjaman_service, pengajuan_service, auth_service):
        self._akun, self._auth = akun, auth_service
        self._ks, self._as, self._ps, self._pgs = (koleksi_service, anggota_service, peminjaman_service, pengajuan_service)

    # menu 
    def _menu_koleksi(self):
        def tambah():
            k = self._ks.tambah({"kode": self.baca_input("Kode"), "judul": self.baca_input("Judul"),
                                 "pengarang": self.baca_input("Pengarang"),
                                 "jenis": self.baca_input("Jenis (umum/majalah/referensi)"),
                                 "stok_total": self.baca_input("Stok total")})
            print(f"Koleksi {k.kode} ditambahkan.")

        def ubah():
            kode = self._id("Kode koleksi")
            self._ks.ubah(kode, {"judul": self.baca_input("Judul baru (kosong=tetap)"),
                                 "pengarang": self.baca_input("Pengarang baru (kosong=tetap)"),
                                 "stok_total": self.baca_input("Stok total baru (kosong=tetap)")})
            print("Koleksi diperbarui.")

        def hapus(): self._ks.hapus(self._id("Kode koleksi")); print("Koleksi dihapus.")

        self._menu("KELOLA KOLEKSI", [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus),
                               ("Lihat semua", lambda: self._tampil_koleksi(self._ks.daftar())),
                               ("Cari", lambda: self._tampil_koleksi(self._ks.cari(self.baca_input("Kata kunci"))))])

    def _menu_anggota(self):
        def daftar():
            a = self._as.daftarkan({"nama": self.baca_input("Nama"),
                                    "jenis": self.baca_input("Jenis (mahasiswa/dosen/umum)")})
            print(f"Anggota terdaftar dengan ID {a.id}.")

        def ubah():
            self._as.ubah(self._id("ID anggota"), {"nama": self.baca_input("Nama baru (kosong=tetap)"),
                                                  "jenis": self.baca_input("Jenis baru (kosong=tetap)")})
            print("Anggota diperbarui.")

        def lihat():
            for a in self._as.daftar():
                print(f"{a.id:<7}{a.nama:<25}{a.jenis():<11}{'aktif' if a.aktif else 'nonaktif'}")

        def detail():
            d = self._as.detail(self._id("ID anggota")); a = d["anggota"]
            print(f"{a.id} - {a.nama} ({a.jenis()}, {'aktif' if a.aktif else 'nonaktif'}), "
                  f"batas pinjam {a.batas_pinjam()}")
            self._tampil_pinjam(d["pinjaman_aktif"])
        self._menu("KELOLA ANGGOTA", [
            ("Daftarkan", daftar), ("Ubah", ubah),
            ("Nonaktifkan", lambda: (self._as.nonaktifkan(self._id("ID anggota")), print("Dinonaktifkan."))),
            ("Aktifkan", lambda: (self._as.aktifkan(self._id("ID anggota")), print("Diaktifkan."))),
            ("Hapus", lambda: (self._as.hapus(self._id("ID anggota")), print("Anggota dihapus."))),
            ("Lihat semua", lihat), ("Detail + pinjaman aktif", detail)])

    def _menu_laporan(self):
        self._menu("LAPORAN", [
            ("Riwayat transaksi", lambda: self._tampil_pinjam(self._ps.riwayat())),
            ("Peminjaman aktif", lambda: self._tampil_pinjam(self._ps.daftar_aktif())),
            ("Peminjaman terlambat", lambda: self._tampil_pinjam(self._ps.daftar_terlambat(self._tgl())))])

    def _menu_peminjaman(self):
        def setujui():
            pg = self._pgs.setujui(self._id("ID pengajuan"), self._tgl())
            print(f"Pengajuan disetujui. Peminjaman {pg.id_peminjaman} dibuat.")

        def tolak():
            self._pgs.tolak(self._id("ID pengajuan"), self.baca_input("Alasan penolakan (boleh kosong)"))
            print("Pengajuan ditolak.")

        def pinjam():
            p = self._ps.pinjam(self._id("ID anggota"), self._id("Kode koleksi"), self._tgl())
            print(f"Berhasil. ID {p.id}, jatuh tempo {p.tgl_jatuh_tempo}.")

        def kembali():
            p = self._ps.kembalikan(self._id("ID peminjaman"), self._tgl())
            print(f"Dikembalikan {p.tgl_kembali}. Denda: Rp{p.denda:,}".replace(",", "."))

        def panjang():
            p = self._ps.perpanjang(self._id("ID peminjaman"), self._tgl())
            print(f"Diperpanjang. Jatuh tempo baru {p.tgl_jatuh_tempo}.")

        self._menu("KELOLA PEMINJAMAN", [
            ("Lihat pengajuan menunggu", lambda: self._tampil_pengajuan(self._pgs.daftar_menunggu())),
            ("Setujui pengajuan (ACC)", setujui), ("Tolak pengajuan", tolak),
            ("Lihat semua pengajuan", lambda: self._tampil_pengajuan(self._pgs.daftar())),
            ("Pinjamkan langsung", pinjam), ("Kembalikan", kembali), ("Perpanjang", panjang)])

    def _menu_akun(self):
        def lihat():
            for a in self._auth.daftar():
                print(f"{a.username:<15}{a.peran():<11}{a.id_anggota or '-'}")

        def tambah_admin():
            self._auth.tambah_admin(self.baca_input("Username admin baru"), self.baca_password("Password"))
            print("Admin ditambahkan.")

        def akun_anggota():
            self._auth.buat_akun_anggota(self._id("ID anggota"), self.baca_input("Username"),
                                         self.baca_password("Password"))
            print("Akun anggota dibuat.")

        def hapus():
            self._auth.hapus(self.baca_input("Username yang dihapus"), self._akun.username)
            print("Akun dihapus.")

        self._menu("KELOLA AKUN", [("Lihat semua akun", lihat), ("Tambah admin", tambah_admin),
                            ("Buatkan akun untuk anggota", akun_anggota), ("Hapus akun", hapus)])

    def _statistik(self):
        return baris_statistik([("Total Koleksi", len(self._ks.daftar())),
                                ("Total Anggota", len(self._as.daftar())),
                                ("Sedang Dipinjam", len(self._ps.daftar_aktif())),
                                ("Terlambat", len(self._ps.daftar_terlambat())),
                                ("Pengajuan Baru", len(self._pgs.daftar_menunggu()))])

    def jalankan(self):
        print(f"\nMasuk sebagai ADMIN: {self._akun.username}")
        aksi = {"1": self._menu_koleksi, "2": self._menu_anggota, "3": self._menu_peminjaman,
                "4": self._menu_laporan, "5": self._menu_akun}
        pilihan = baris_pilihan(["Kelola Koleksi", "Kelola Anggota", "Kelola Peminjaman",
                                 "Laporan", "Kelola Akun"])
        while True:
            print("\n" + kotak("SISTEM MANAJEMEN PERPUSTAKAAN", self._statistik(), pilihan))
            p = self.baca_input("Pilih")
            if p == "0": print("Anda telah logout."); return
            aksi.get(p, lambda: print("Pilihan tidak valid."))()
