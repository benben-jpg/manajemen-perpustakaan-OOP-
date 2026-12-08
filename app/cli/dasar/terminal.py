import getpass

from app.cli.dasar.kotak import baris_pilihan, kotak
from app.exceptions import PerpustakaanError, ValidasiError
from app.validasi import parse_tanggal


class Terminal:
    def baca(self, perintah):
        return input(f"{perintah}: ").strip()

    def baca_rahasia(self, perintah):
        return getpass.getpass(f"{perintah}: ")

    def baca_sandi_baru(self, perintah="Kata sandi", boleh_kosong=False):
        sandi = self.baca_rahasia(perintah)
        if not sandi and boleh_kosong:
            return ""
        if sandi != self.baca_rahasia("Ulangi kata sandi"):
            raise ValidasiError("Kata sandi dan pengulangannya tidak sama.")
        return sandi

    def baca_tanggal(self):
        teks = self.baca("Tanggal (YYYY-MM-DD, kosong = hari ini)")
        return parse_tanggal(teks) if teks else None

    def konfirmasi(self, pertanyaan):
        """Tanya ya/tidak sebelum tindakan yang tidak bisa dibatalkan."""
        return self.baca(f"{pertanyaan} (y/n)").lower() in ("y", "ya")

    def aman(self, aksi):
        try:
            aksi()
        except PerpustakaanError as e:
            print(f"\n[GAGAL] {e}")
        except OSError as e:
            print(f"\n[GAGAL] Berkas data tidak dapat diakses (tutup dulu jika dibuka di aplikasi lain): {e}")

    def tampilkan_kotak(self, judul, *bagian):
        print("\n" + kotak(judul.upper(), *bagian))

    def submenu(self, judul, opsi, label_keluar="Kembali", ringkasan=None):
        """Loop menu berkotak. `opsi` (dict) dan `ringkasan` (list baris) boleh berupa fungsi
        tanpa argumen agar isinya (mis. statistik/jumlah) diperbarui setiap menu ditampilkan."""
        while True:
            daftar = opsi() if callable(opsi) else opsi
            statistik = ringkasan() if callable(ringkasan) else ringkasan
            self.tampilkan_kotak(judul, statistik or [], baris_pilihan(daftar, label_keluar))
            pilihan = self.baca("Pilih menu")
            if pilihan == "0":
                return
            if pilihan in daftar:
                self.aman(daftar[pilihan][1])
            else:
                print("[GAGAL] Pilihan tidak valid.")

    @staticmethod
    def tabel(kolom, baris):
        if not baris:
            print("(tidak ada data)")
            return
        lebar = [max(len(str(x)) for x in [kolom[i]] + [b[i] for b in baris]) for i in range(len(kolom))]
        print(" | ".join(str(k).ljust(w) for k, w in zip(kolom, lebar)))
        print("-+-".join("-" * w for w in lebar))
        for b in baris:
            print(" | ".join(str(x).ljust(w) for x, w in zip(b, lebar)))
