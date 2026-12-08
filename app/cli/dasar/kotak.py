"""Penggambar kotak menu: judul di atas, lalu tiap bagian dipisah garis ganda."""
LEBAR_MIN = 46


def kotak(judul, *bagian):
    bagian = [list(b) for b in bagian if b]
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


def baris_pilihan(opsi, label_keluar):
    """opsi: dict {nomor: (label, fungsi)} -> ['1. Label', ..., '0. Keluar']."""
    return [f"{nomor}. {label}" for nomor, (label, _) in opsi.items()] + [f"0. {label_keluar}"]
