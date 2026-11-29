
class ErrorSistema(Exception):
    """Excepción base del sistema Software FJ."""
    pass


class ClienteInvalidoError(ErrorSistema):
    """Error relacionado con los datos del cliente."""
    pass


class ServicioInvalidoError(ErrorSistema):
    """Error relacionado con los datos del servicio."""
    pass


class ServicioNoDisponibleError(ErrorSistema):
    """Error generado cuando un servicio no está disponible."""
    pass


class ReservaInvalidaError(ErrorSistema):
    """Error relacionado con las operaciones de reserva."""
    pass


class CalculoCostoError(ErrorSistema):
    """Error generado durante el cálculo de costos."""
    pass
