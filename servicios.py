
from abc import abstractmethod
from math import isfinite
from entidad import Entidad
from excepciones import ServicioInvalidoError

class Servicio(Entidad):
    """Clase abstracta que representa los servicios de Software FJ."""

    def __init__(self, identificador, nombre, tarifa):
        super().__init__(identificador)
        self._nombre = nombre
        self._tarifa = tarifa
        self._disponible = True

    @property
    def nombre(self):
        return self._nombre

    @property
    def disponible(self):
        return self._disponible

    def cambiar_disponibilidad(self, estado):
        if not isinstance(estado, bool):
            raise ServicioInvalidoError("El estado debe ser booleano.")
        self._disponible = estado

    def validar(self):
        """Valida los datos generales del servicio."""

        if not isinstance(self._nombre, str) or not self._nombre.strip():
            raise ServicioInvalidoError("El nombre del servicio es obligatorio.")

        if (
            type(self._tarifa) not in (int, float)
            or not isfinite(self._tarifa)
            or self._tarifa <= 0
        ):
            raise ServicioInvalidoError("La tarifa debe ser un número positivo.")

        return True

    def validar_calculo(self, duracion, descuento, impuesto):
        """Valida los parámetros utilizados para calcular costos."""

        for valor in (duracion, descuento, impuesto):
            if type(valor) not in (int, float) or not isfinite(valor):
                raise ServicioInvalidoError("Los parámetros deben ser numéricos y finitos.")

        if duracion <= 0:
            raise ServicioInvalidoError("La duración debe ser mayor que cero.")

        if not 0 <= descuento <= 100:
            raise ServicioInvalidoError("El descuento debe estar entre 0 y 100.")

        if impuesto < 0:
            raise ServicioInvalidoError("El impuesto no puede ser negativo.")

    def aplicar_ajustes(self, costo, descuento, impuesto):
        """Aplica descuentos e impuestos al costo base."""

        costo = costo * (1 - descuento / 100)
        costo = costo * (1 + impuesto / 100)

        if not isfinite(costo):
            raise ServicioInvalidoError("El costo calculado no es válido.")

        return round(costo, 2)

    @abstractmethod
    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        pass

    @abstractmethod
    def describir(self):
        pass


class ReservaSala(Servicio):
    """Servicio de reserva de salas."""

    def __init__(self, identificador, nombre, tarifa, capacidad):
        super().__init__(identificador, nombre, tarifa)
        self._capacidad = capacidad
        self.validar()

    def validar(self):
        super().validar()

        if type(self._capacidad) is not int or self._capacidad <= 0:
            raise ServicioInvalidoError("La capacidad debe ser un entero positivo.")

        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        self.validar_calculo(duracion, descuento, impuesto)
        costo = self._tarifa * duracion
        return self.aplicar_ajustes(costo, descuento, impuesto)

    def describir(self):
        return (
            f"Sala: {self.nombre} | "
            f"Capacidad: {self._capacidad} personas | "
            f"Tarifa por hora: ${self._tarifa}"
        )


class AlquilerEquipo(Servicio):
    """Servicio de alquiler de equipos."""

    def __init__(self, identificador, nombre, tarifa, cantidad):
        super().__init__(identificador, nombre, tarifa)
        self._cantidad = cantidad
        self.validar()

    def validar(self):
        super().validar()

        if type(self._cantidad) is not int or self._cantidad <= 0:
            raise ServicioInvalidoError("La cantidad debe ser un entero positivo.")

        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        self.validar_calculo(duracion, descuento, impuesto)
        costo = self._tarifa * duracion * self._cantidad
        return self.aplicar_ajustes(costo, descuento, impuesto)

    def describir(self):
        return (
            f"Equipo: {self.nombre} | "
            f"Cantidad: {self._cantidad} | "
            f"Tarifa por unidad y hora: ${self._tarifa}"
        )


class Asesoria(Servicio):
    """Servicio de asesorías especializadas."""

    def __init__(self, identificador, nombre, tarifa, especialidad):
        super().__init__(identificador, nombre, tarifa)
        self._especialidad = especialidad
        self.validar()

    def validar(self):
        super().validar()

        if (
            not isinstance(self._especialidad, str)
            or not self._especialidad.strip()
        ):
            raise ServicioInvalidoError("La especialidad es obligatoria.")

        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        self.validar_calculo(duracion, descuento, impuesto)
        costo = self._tarifa * duracion
        return self.aplicar_ajustes(costo, descuento, impuesto)

    def describir(self):
        return (
            f"Asesoría: {self.nombre} | "
            f"Especialidad: {self._especialidad} | "
            f"Tarifa por hora: ${self._tarifa}"
        )

