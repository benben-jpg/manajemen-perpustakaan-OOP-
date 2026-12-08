"""User: melihat data diri dan mengganti kata sandi sendiri."""
from app.cli.dasar import Menu


class MenuProfil(Menu):
    judul = "Profil Saya"

    def __init__(self, terminal, tampilan, layanan, akun_service, akun_saya):
        super().__init__(terminal, tampilan)
        self._layanan = layanan
        self._akun = akun_service
        self._saya = akun_saya

    def opsi(self):
        return {
            "1": ("Lihat profil & batas pinjam", self._lihat),
            "2": ("Ganti kata sandi", self._ganti_sandi),
        }

    def _lihat(self):
        d = self._layanan.profil()
        a = d["anggota"]
        print(f"\n[{a.id}] {a.nama} ({a.jenis()}, {'aktif' if a.aktif else 'nonaktif'})")
        print(f"Pinjaman aktif: {len(d['pinjaman_aktif'])} dari batas {d['batas_pinjam']}")
        self._tampil.peminjaman(d["pinjaman_aktif"])

    def _ganti_sandi(self):
        lama = self._t.baca_rahasia("Kata sandi lama")
        self._akun.ganti_sandi(self._saya.username, lama, self._t.baca_sandi_baru("Kata sandi baru"))
        print("\n[OK] Kata sandi diganti.")
