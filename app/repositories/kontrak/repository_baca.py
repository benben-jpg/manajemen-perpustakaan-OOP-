from abc import ABC, abstractmethod


class RepositoryBaca(ABC):

    @abstractmethod
    def muat_semua(self):
        ...

    @abstractmethod
    def cari(self, kunci):
        """Kembalikan objek dengan kunci tersebut, atau None."""
