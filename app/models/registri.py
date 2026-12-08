from app.exceptions import ValidasiError


class Registri:
    def __init__(self, nama_objek):
        self._nama_objek = nama_objek
        self._kelas = {}

    def daftar(self, kelas):
        jenis = getattr(kelas, "JENIS", None)
        if not jenis:
            raise TypeError(f"{kelas.__name__} harus punya atribut JENIS sebelum didaftarkan.")
        self._kelas[jenis] = kelas
        return kelas

    def buat(self, jenis, *args, **kw):
        kunci = str(jenis).strip().lower()
        if kunci not in self._kelas:
            raise ValidasiError(f"Jenis {self._nama_objek} harus: " + ", ".join(self._kelas))
        return self._kelas[kunci](*args, **kw)

    def __contains__(self, jenis):
        return str(jenis).strip().lower() in self._kelas

    def __iter__(self):
        return iter(self._kelas)

    def __getitem__(self, jenis):
        return self._kelas[str(jenis).strip().lower()]
