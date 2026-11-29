
import logging
from pathlib import Path

# Ubicación del archivo de logs
ruta_log = Path(__file__).resolve().parent / "sistema.log"

# Configuración del registro de eventos
logging.basicConfig(
    filename=ruta_log,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def registrar_evento(mensaje):
    """Registra una operación exitosa."""
    logging.info(mensaje)


def registrar_error(mensaje):
    """Registra un error del sistema."""
    logging.error(mensaje)


def registrar_advertencia(mensaje):
    """Registra una advertencia."""
    logging.warning(mensaje)

