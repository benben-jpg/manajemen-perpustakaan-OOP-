"""Fungsi bantu bersama untuk semua menu CLI."""
from datetime import date
from getpass import getpass

from app.cli.tampilan import baris_pilihan, kotak
from app.exceptions import PerpustakaanError, ValidasiError


class MenuDasar:

    def baca_input(self, label): 
        return input(f"{label}: ").strip()

    def _id(self, label): 
        return self.baca_input(label).upper()

    def _tgl(self):
        s = self.baca_input("Tanggal YYYY-MM-DD (kosong = hari ini)")
        if not s: 
            return None
        try: 
            return date.fromisoformat(s)
        except ValueError: 
            raise ValidasiError("Format tanggal salah, gunakan YYYY-MM-DD.")

    def _aman(self, fungsi):
        try: 
            fungsi()
        except PerpustakaanError as e: 
            print(f"[GAGAL] {e}")
        except ValueError as e: 
            print(f"[GAGAL] Input tidak valid: {e}")
        except OSError as e: 
            print(f"[GAGAL] File tidak bisa diakses (tutup dulu jika dibuka di aplikasi lain): {e}")

    def _menu(self, judul, pilihan):
        while True:
            print("\n" + kotak(judul, baris_pilihan([nama for nama, _ in pilihan], "Kembali")))
            p = self.baca_input("Pilih")
            if p == "0": 
                return
            if p.isdigit() and 1 <= int(p) <= len(pilihan): self._aman(pilihan[int(p) - 1][1])
            else: 
                print("Pilihan tidak valid.")

    @staticmethod
    def _tampil_koleksi(daftar):
        print(f"{'KODE':<7}{'JUDUL':<32}{'PENGARANG':<20}{'JENIS':<10}STOK")
        for k in daftar:
            print(f"{k.kode:<7}{k.judul[:30]:<32}{k.pengarang[:18]:<20}{k.jenis():<10}{k.stok_tersedia}/{k.stok_total}")
        if not daftar: 
            print("(kosong)")

    @staticmethod
    def _tampil_pinjam(daftar):
        print(f"{'ID':<6}{'ANGGOTA':<9}{'KOLEKSI':<9}{'PINJAM':<12}{'TEMPO':<12}{'KEMBALI':<12}{'DENDA':<9}STATUS")
        for p in daftar:
            print(f"{p.id:<6}{p.id_anggota:<9}{p.kode_koleksi:<9}{p.tgl_pinjam!s:<12}{p.tgl_jatuh_tempo!s:<12}"
                  f"{(p.tgl_kembali or '-')!s:<12}{p.denda:<9}{p.status}")
        if not daftar: 
            print("(kosong)")

    @staticmethod
    def _tampil_pengajuan(daftar):
        print(f"{'ID':<6}{'ANGGOTA':<9}{'KOLEKSI':<9}{'DIAJUKAN':<12}{'STATUS':<11}KETERANGAN")
        for p in daftar:
            ket = f"peminjaman {p.id_peminjaman}" if p.id_peminjaman else p.catatan
            print(f"{p.id:<6}{p.id_anggota:<9}{p.kode_koleksi:<9}{p.tgl_ajuan!s:<12}{p.status:<11}{ket}")
        if not daftar: 
            print("(kosong)")

    def baca_password(self, label): 
        return getpass(f"{label}: ")
