from abc import abstractmethod

from app.repositories.kontrak.repository import Repository


class RepositoryPeminjaman(Repository):

    @abstractmethod
    def aktif_milik(self, id_anggota):
        ...

    @abstractmethod
    def aktif_untuk(self, kode):
        ...
