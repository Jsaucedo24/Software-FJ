from abc import ABC, abstractmethod


class Entidad(ABC):
    """Clase abstracta general del sistema."""

    def __init__(self, identificador):
        self._identificador = identificador

    @property
    def identificador(self):
        return self._identificador

    @abstractmethod
    def describir(self):
        pass

    @abstractmethod
    def validar(self):
        pass
