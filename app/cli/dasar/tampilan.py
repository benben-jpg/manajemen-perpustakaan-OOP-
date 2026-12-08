from datetime import date

from app.cli.dasar.terminal import Terminal


def rupiah(nilai):
    return "Rp" + f"{nilai:,}".replace(",", ".")


def potong(teks, panjang):
    return teks if len(teks) <= panjang else teks[: panjang - 3] + "..."


class Tampilan:
    def __init__(self, koleksi_service, anggota_service=None, hari_ini=date.today):
        self._koleksi = koleksi_service
        self._anggota = anggota_service
        self._hari_ini = hari_ini

    def koleksi(self, daftar):
        Terminal.tabel(
            ["Kode", "Judul", "Pengarang", "Jenis", "Stok"],
            [[k.kode, potong(k.judul, 40), potong(k.pengarang, 28), k.jenis(),
              f"{k.stok_tersedia}/{k.stok_total}"] for k in daftar],
        )

    def anggota(self, daftar):
        Terminal.tabel(
            ["ID", "Nama", "Jenis", "Status", "Batas"],
            [[a.id, a.nama, a.jenis(), "aktif" if a.aktif else "nonaktif", a.batas_pinjam()] for a in daftar],
        )

    def peminjaman(self, daftar):
        koleksi = {k.kode: k for k in self._koleksi.daftar()}
        anggota = {a.id: a for a in self._anggota.daftar()} if self._anggota else None
        hari_ini = self._hari_ini()
        kolom = ["ID"] + (["Anggota"] if anggota is not None else []) + [
            "Koleksi", "Pinjam", "Jatuh Tempo", "Kembali", "Telat(hr)", "Denda", "Status"]
        baris = []
        for p in daftar:
            k = koleksi.get(p.kode_koleksi)
            telat = p.hari_terlambat(hari_ini if p.aktif() else p.tgl_kembali)
            b = [p.id]
            if anggota is not None:
                a = anggota.get(p.id_anggota)
                b.append(f"{p.id_anggota} {potong(a.nama, 16) if a else '(dihapus)'}")
            b += [
                f"{p.kode_koleksi} {potong(k.judul, 24) if k else '(dihapus)'}",
                p.tgl_pinjam.isoformat(),
                p.tgl_jatuh_tempo.isoformat(),
                p.tgl_kembali.isoformat() if p.tgl_kembali else "-",
                telat or "-",
                "-" if p.aktif() else rupiah(p.denda),
                p.status,
            ]
            baris.append(b)
        Terminal.tabel(kolom, baris)

    def pengajuan(self, daftar):
        koleksi = {k.kode.upper(): k for k in self._koleksi.daftar()}
        anggota = {a.id.upper(): a for a in self._anggota.daftar()} if self._anggota else None
        kolom = ["ID"] + (["Anggota"] if anggota is not None else []) + [
            "Koleksi", "Diajukan", "Status", "Keterangan"]
        baris = []
        for p in daftar:
            k = koleksi.get(p.kode_koleksi.upper())
            b = [p.id]
            if anggota is not None:
                a = anggota.get(p.id_anggota.upper())
                b.append(f"{p.id_anggota} {potong(a.nama, 16) if a else '(dihapus)'}")
            keterangan = f"jadi peminjaman {p.id_peminjaman}" if p.id_peminjaman else (p.catatan or "-")
            b += [
                f"{p.kode_koleksi} {potong(k.judul, 24) if k else '(dihapus)'}",
                p.tgl_ajuan.isoformat(), p.status, keterangan,
            ]
            baris.append(b)
        Terminal.tabel(kolom, baris)

    def akun(self, daftar):
        Terminal.tabel(
            ["Nama Pengguna", "Peran", "ID Anggota"],
            [[a.username, a.peran, a.id_anggota or "-"] for a in daftar],
        )
