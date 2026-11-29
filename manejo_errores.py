
from excepciones import ErrorSistema
from registro_logs import registrar_evento, registrar_error


def ejecutar_operacion(descripcion, operacion):
    """Ejecuta una operación y controla posibles errores."""

    print(f"\nOperación: {descripcion}")

    try:
        resultado = operacion()

    except ErrorSistema as error:
        print(f"Error controlado: {error}")
        registrar_error(f"{descripcion}: {error}")

        if error.__cause__ is not None:
            registrar_error(f"Causa original: {error.__cause__}")

    except Exception as error:
        print(f"Error inesperado: {error}")
        registrar_error(f"{descripcion}: {error}")

    else:
        print(f"Resultado: {resultado}")
        registrar_evento(f"{descripcion}: operación exitosa")
        return resultado

    finally:
        registrar_evento(f"Operación finalizada: {descripcion}")
        print("Operación finalizada.")
