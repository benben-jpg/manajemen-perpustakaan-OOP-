from app.repositories.penyimpanan.penyimpanan import Penyimpanan

class PenyimpananMemori(Penyimpanan):

    nama = "memori"

    def __init__(self):
        self._baris = []

    def baca(self):
        return [dict(b) for b in self._baris]

    def tulis(self, baris):
        self._baris = [{k: str(v) for k, v in b.items()} for b in baris]
