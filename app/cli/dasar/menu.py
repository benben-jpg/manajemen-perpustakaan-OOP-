from abc import ABC, abstractmethod


class Menu(ABC):
    judul = ""
    label_keluar = "Kembali"

    def __init__(self, terminal, tampilan):
        self._t = terminal
        self._tampil = tampilan

    @abstractmethod
    def opsi(self):
        """Kembalikan dict {nomor: (label, fungsi)}."""

    def ringkasan(self):
        """Baris statistik di bawah judul kotak (opsional). Dipanggil ulang tiap menu tampil."""
        return None

    def jalankan(self):
        self._t.submenu(self.judul, self.opsi, self.label_keluar, self.ringkasan)
