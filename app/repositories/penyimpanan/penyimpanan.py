from abc import ABC, abstractmethod

class Penyimpanan(ABC):

    nama = "penyimpanan"  

    @abstractmethod
    def baca(self):
        """Kembalikan list of dict (satu dict per baris)."""

    @abstractmethod
    def tulis(self, baris):
        """Ganti seluruh isi dengan daftar baris (list of dict)."""
