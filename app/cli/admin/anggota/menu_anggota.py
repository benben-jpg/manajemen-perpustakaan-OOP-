from app.cli.dasar import Menu

class MenuAnggota(Menu):
    judul = "Kelola Anggota"

    def __init__(self, terminal, tampilan, anggota_service, akun_service):
        super().__init__(terminal, tampilan)
        self._anggota = anggota_service
        self._akun = akun_service

    def opsi(self):
        return {
            "1": ("Lihat semua anggota", lambda: self._tampil.anggota(self._anggota.daftar())),
            "2": ("Detail anggota & pinjaman aktif", self._detail),
            "3": ("Daftarkan anggota", self._daftar),
            "4": ("Ubah anggota", self._ubah),
            "5": ("Nonaktifkan anggota", lambda: self._ubah_status(self._anggota.nonaktifkan)),
            "6": ("Aktifkan anggota", lambda: self._ubah_status(self._anggota.aktifkan)),
            "7": ("Hapus anggota", self._hapus),
        }

    def _detail(self):
        d = self._anggota.detail(self._t.baca("ID anggota"))
        a = d["anggota"]
        print(f"\n[{a.id}] {a.nama} ({a.jenis()}, {'aktif' if a.aktif else 'nonaktif'})")
        print(f"Pinjaman aktif: {len(d['pinjaman_aktif'])} dari batas {d['batas_pinjam']}")
        self._tampil.peminjaman(d["pinjaman_aktif"])

    def _daftar(self):
        a = self._anggota.daftarkan({
            "jenis": self._t.baca("Jenis (mahasiswa/dosen/umum)"),
            "nama": self._t.baca("Nama"),
        })
        print(f"\n[OK] Anggota terdaftar: [{a.id}] {a.nama} ({a.jenis()})")
        sandi = self._t.baca_sandi_baru("Kata sandi akun anggota (kosong = atur nanti)", boleh_kosong=True)
        if sandi:
            self._akun.atur_sandi_anggota(a.id, sandi)
            print(f"[OK] Akun login dibuat. Nama pengguna: {a.id}")

    def _ubah(self):
        id_anggota = self._t.baca("ID anggota yang diubah")
        print("Kosongkan isian bila tidak ingin diubah.")
        a = self._anggota.ubah(id_anggota, {
            "nama": self._t.baca("Nama baru"),
            "jenis": self._t.baca("Jenis baru (mahasiswa/dosen/umum)"),
        })
        print(f"\n[OK] Anggota diperbarui: [{a.id}] {a.nama} ({a.jenis()})")

    def _ubah_status(self, aksi):
        a = aksi(self._t.baca("ID anggota"))
        print(f"\n[OK] [{a.id}] {a.nama} sekarang {'aktif' if a.aktif else 'nonaktif'}.")

    def _hapus(self):
        id_anggota = self._t.baca("ID anggota yang dihapus")
        if not self._t.konfirmasi(f"Hapus anggota '{id_anggota}' beserta akun loginnya?"):
            print("Dibatalkan.")
            return
        self._anggota.hapus(id_anggota)
        print("\n[OK] Anggota dan akun loginnya dihapus.")
