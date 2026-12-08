from abc import abstractmethod

from app.repositories.kontrak.repository_baca import RepositoryBaca


class Repository(RepositoryBaca):

    @abstractmethod
    def tambah(self, obj):
        ...

    @abstractmethod
    def perbarui(self, obj):
        ...

    @abstractmethod
    def hapus(self, kunci):
        ...

    @abstractmethod
    def buat_kunci_baru(self, awalan, lebar=3):
        ...
