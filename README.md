# Sistem Manajemen Perpustakaan (OOP, CLI)

Aplikasi perpustakaan berbasis terminal dengan Python murni (tanpa library tambahan), data disimpan
di file CSV. Menerapkan enkapsulasi, pewarisan, polimorfisme, abstraksi, dan prinsip SOLID.

## Menjalankan

```
python main.py          # Python 3.9+
python -m unittest discover -s tests
```

Pemakaian pertama: jika belum ada akun admin, aplikasi meminta Anda membuatnya.
Lupa sandi admin? Kosongkan isi `data/akun.csv` lalu jalankan ulang.

## Peran dan menu

**Layar awal**: Masuk, Daftar sebagai anggota baru (mandiri), Keluar.
Admin masuk dengan nama pengguna admin; anggota masuk dengan **ID anggota** (mis. `A001`).

**Admin** (dashboard: total koleksi, anggota, sedang dipinjam, terlambat, pengajuan baru)
1. Kelola Koleksi: lihat, cari, tambah (kode otomatis), ubah, hapus
2. Kelola Anggota: lihat, detail + pinjaman aktif, daftarkan, ubah, (non)aktifkan, hapus
3. Pengajuan Peminjaman: lihat yang menunggu, setujui (ACC), tolak + alasan, lihat semua
4. Transaksi Peminjaman: pinjamkan langsung, kembalikan, perpanjang
5. Laporan: riwayat semua, per anggota, sedang berjalan, terlambat (per tanggal)
6. Kelola Akun: lihat, tambah admin, buat/atur ulang sandi anggota, hapus akun, ganti sandi saya

**Anggota** (dashboard: nama, jenis + batas pinjam, sedang dipinjam, terlambat, pengajuan menunggu)
1. Katalog Koleksi: lihat semua, cari
2. Pinjaman Saya: ajukan peminjaman, status pengajuan, kembalikan, perpanjang, pinjaman berjalan, riwayat
3. Profil Saya: lihat profil, ganti kata sandi

Anggota hanya bisa mengurus peminjamannya sendiri. Tindakan hapus meminta konfirmasi (y/n).

## Aturan bisnis

| Koleksi    | Durasi  | Denda/hari |   | Anggota   | Batas pinjam |
|------------|---------|------------|---|-----------|--------------|
| Umum       | 14 hari | Rp10.000   |   | Mahasiswa | 3            |
| Majalah    | 7 hari  | Rp5.000    |   | Dosen     | 5            |
| Referensi  | 3 hari  | Rp15.000   |   | Umum      | 2            |

- Anggota nonaktif, stok habis, batas pinjam tercapai, atau koleksi sama yang belum dikembalikan: ditolak.
- Perpanjangan: sekali saja, +7 hari, tidak bisa bila sudah terlambat.
- Pengajuan dicek saat diajukan **dan** dicek ulang saat admin menyetujui.
- Koleksi/anggota dengan pinjaman aktif tidak bisa dihapus. Admin terakhir dan akun yang sedang dipakai tidak bisa dihapus.

## Struktur

```
app/
  models/         Koleksi, Anggota, Peminjaman, Pengajuan, Akun (+ Registri jenis: terbuka untuk ekstensi)
  repositories/   kontrak (baca / ubah / peminjaman), penyimpanan CSV (atomik) & memori, repo per entitas
  services/       aturan bisnis: koleksi, anggota, peminjaman, pengajuan, akun, registrasi, layanan anggota
  cli/            dasar (kotak, terminal, tampilan), masuk, admin/*, user/*
  bootstrap.py    merakit semua dependensi (hari_ini dapat disuntikkan untuk pengujian)
data/             koleksi, anggota, peminjaman, pengajuan, akun (.csv)
```
