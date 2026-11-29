
import re
from entidad import Entidad


class Cliente(Entidad):
    """Clase encargada de gestionar los datos del cliente."""

    def __init__(self, identificador, nombre, documento, correo, telefono):
        super().__init__(identificador)

        # Atributos privados para aplicar encapsulación
        self.__nombre = nombre
        self.__documento = documento
        self.__correo = correo
        self.__telefono = telefono

        # Validamos los datos al crear el cliente
        self.validar()

    @property
    def nombre(self):
        return self.__nombre

    @property
    def documento(self):
        return self.__documento

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    def validar(self):
        """Valida los datos personales del cliente."""

        if not isinstance(self.__nombre, str) or not self.__nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        if not isinstance(self.__documento, str) or not self.__documento.isdigit():
            raise ValueError("El documento debe contener solo números.")

        if not isinstance(self.__correo, str) or not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", self.__correo
        ):
            raise ValueError("El correo electrónico no es válido.")

        if not isinstance(self.__telefono, str) or not re.fullmatch(
            r"[0-9]{10}", self.__telefono
        ):
            raise ValueError("El teléfono debe contener 10 dígitos.")

        return True

    def describir(self):
        """Retorna la información general del cliente."""

        return (
            f"ID: {self.identificador} | "
            f"Nombre: {self.__nombre} | "
            f"Documento: {self.__documento} | "
            f"Correo: {self.__correo} | "
            f"Teléfono: {self.__telefono}"
        )
