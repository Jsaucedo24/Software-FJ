
from math import isfinite
from entidad import Entidad
from cliente import Cliente
from servicios import Servicio
from excepciones import (
    ReservaInvalidaError,
    ServicioNoDisponibleError,
    ServicioInvalidoError,
    CalculoCostoError
)

class Reserva(Entidad):
    """Clase encargada de gestionar las reservas de servicios."""

    def __init__(self, identificador, cliente, servicio, duracion):
        super().__init__(identificador)

        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__estado = "Pendiente"
        self.__costo = 0

        self.validar()

    @property
    def estado(self):
        return self.__estado

    @property
    def costo(self):
        return self.__costo

    def validar(self):
        """Valida los datos necesarios para crear una reserva."""

        if not isinstance(self.__cliente, Cliente):
            raise ReservaInvalidaError("El cliente no es válido.")

        if not isinstance(self.__servicio, Servicio):
            raise ReservaInvalidaError("El servicio no es válido.")

        if (
            type(self.__duracion) not in (int, float)
            or not isfinite(self.__duracion)
            or self.__duracion <= 0
        ):
            raise ReservaInvalidaError("La duración debe ser mayor que cero.")

        return True

    def confirmar(self):
        """Confirma la reserva si el servicio está disponible."""

        if self.__estado != "Pendiente":
            raise ReservaInvalidaError("Solo se pueden confirmar reservas pendientes.")

        if not self.__servicio.disponible:
            raise ServicioNoDisponibleError("El servicio no está disponible.")

        self.__servicio.cambiar_disponibilidad(False)
        self.__estado = "Confirmada"

        return "Reserva confirmada correctamente."

    def cancelar(self):
        """Cancela una reserva pendiente o confirmada."""

        if self.__estado not in ("Pendiente", "Confirmada"):
            raise ReservaInvalidaError("No se puede cancelar esta reserva.")

        if self.__estado == "Confirmada":
            self.__servicio.cambiar_disponibilidad(True)

        self.__estado = "Cancelada"

        return "Reserva cancelada correctamente."


    def procesar(self, descuento=0, impuesto=0):
        """Calcula el costo y finaliza una reserva confirmada."""

        if self.__estado != "Confirmada":
            raise ReservaInvalidaError(
                "La reserva debe estar confirmada."
            )

        try:
            self.__costo = self.__servicio.calcular_costo(
                self.__duracion, descuento, impuesto
            )

        except (ServicioInvalidoError, ArithmeticError) as error:
            raise CalculoCostoError(
                "No fue posible calcular el costo de la reserva."
            ) from error

        self.__estado = "Procesada"
        self.__servicio.cambiar_disponibilidad(True)

        return self.__costo

    def describir(self):
        """Retorna la información general de la reserva."""

        return (
            f"Reserva: {self.identificador} | "
            f"Cliente: {self.__cliente.nombre} | "
            f"Servicio: {self.__servicio.nombre} | "
            f"Duración: {self.__duracion} horas | "
            f"Estado: {self.__estado} | "
            f"Costo: ${self.__costo}"
        )
