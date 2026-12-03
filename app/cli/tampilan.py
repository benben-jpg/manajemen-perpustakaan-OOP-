"""Penggambar kotak menu untuk antarmuka CLI."""
LEBAR_MIN = 46


def kotak(judul, *bagian):
    """Judul di bagian atas, lalu tiap bagian (daftar baris teks) dipisah garis ganda."""
    semua = [judul] + [baris for blok in bagian for baris in blok]
    lebar = max(LEBAR_MIN, max(len(b) for b in semua) + 4)
    garis = "═" * lebar
    hasil = [f"╔{garis}╗", f"║{judul.center(lebar)}║"]
    for blok in bagian:
        hasil.append(f"╠{garis}╣")
        hasil += [f"║ {baris:<{lebar - 1}}║" for baris in blok]
    hasil.append(f"╚{garis}╝")
    return "\n".join(hasil)


def baris_statistik(pasangan):
    """[('Total Koleksi', 125), ...] -> baris dengan titik dua yang sejajar."""
    lebar = max(len(label) for label, _ in pasangan)
    return [f"{label:<{lebar}} : {nilai}" for label, nilai in pasangan]


def baris_pilihan(pilihan, tutup="Keluar"):
    return [f"{i}. {nama}" for i, nama in enumerate(pilihan, 1)] + [f"0. {tutup}"]
