
from cliente import Cliente
from servicios import ReservaSala, AlquilerEquipo, Asesoria
from reserva import Reserva
from manejo_errores import ejecutar_operacion
from registro_logs import registrar_evento

# Almacenamiento de objetos en memoria
clientes = []
servicios = []
reservas = []


def agregar_cliente(*datos):
    cliente = Cliente(*datos)
    clientes.append(cliente)
    return cliente.describir()


def agregar_servicio(tipo, *datos):
    servicio = tipo(*datos)
    servicios.append(servicio)
    return servicio.describir()


def crear_reserva(identificador, cliente, servicio, duracion):
    reserva = Reserva(
        identificador, cliente, servicio, duracion
    )
    reservas.append(reserva)
    return reserva.describir()


def main():
    print("=" * 50)
    print("SISTEMA DE GESTIÓN SOFTWARE FJ")
    print("=" * 50)

    registrar_evento("Inicio del sistema Software FJ")

    # Simulación 1: Cliente válido
    ejecutar_operacion(
        "1. Registro de cliente válido",
        lambda: agregar_cliente(
            1, "Carlos Perez", "12345678",
            "carlos@gmail.com", "3001234567"
        )
    )

    # Simulación 2: Cliente inválido
    ejecutar_operacion(
        "2. Registro de cliente inválido",
        lambda: agregar_cliente(
            2, "", "87654321",
            "correo_invalido", "123"
        )
    )

    # Simulación 3: Registro de sala
    ejecutar_operacion(
        "3. Registro de sala",
        lambda: agregar_servicio(
            ReservaSala, 1, "Sala principal", 50000, 20
        )
    )

    # Simulación 4: Registro de equipos
    ejecutar_operacion(
        "4. Registro de equipos",
        lambda: agregar_servicio(
            AlquilerEquipo, 2, "Computadores", 20000, 3
        )
    )

    # Simulación 5: Registro de asesoría
    ejecutar_operacion(
        "5. Registro de asesoría",
        lambda: agregar_servicio(
            Asesoria, 3, "Asesoría tecnológica",
            80000, "Desarrollo de software"
        )
    )

    # Simulación 6: Servicio inválido
    ejecutar_operacion(
        "6. Registro de servicio inválido",
        lambda: agregar_servicio(
            ReservaSala, 4, "Sala secundaria", -50000, 10
        )
    )

    # Simulación 7: Creación de reserva
    ejecutar_operacion(
        "7. Creación de reserva válida",
        lambda: crear_reserva(
            1, clientes[0], servicios[0], 2
        )
    )

    # Simulación 8: Duración inválida
    ejecutar_operacion(
        "8. Reserva con duración inválida",
        lambda: crear_reserva(
            2, clientes[0], servicios[0], -3
        )
    )

    # Simulación 9: Confirmación de reserva
    ejecutar_operacion(
        "9. Confirmación de reserva",
        lambda: reservas[0].confirmar()
    )

    # Simulación 10: Segunda reserva de la misma sala
    ejecutar_operacion(
        "10. Creación de segunda reserva",
        lambda: crear_reserva(
            3, clientes[0], servicios[0], 3
        )
    )

    # Simulación 11: Servicio no disponible
    ejecutar_operacion(
        "11. Confirmación de servicio no disponible",
        lambda: reservas[1].confirmar()
    )

    # Simulación 12: Descuento inválido
    ejecutar_operacion(
        "12. Procesamiento con descuento inválido",
        lambda: reservas[0].procesar(150)
    )

    # Simulación 13: Procesamiento exitoso
    ejecutar_operacion(
        "13. Procesamiento con descuento e impuesto",
        lambda: reservas[0].procesar(10, 19)
    )

    # Simulación 14: Cancelación de reserva
    ejecutar_operacion(
        "14. Cancelación de reserva",
        lambda: reservas[1].cancelar()
    )

    # Simulación 15: Polimorfismo
    def calcular_servicios():
        for servicio in servicios:
            print(servicio.describir())
            print(
                f"Costo por 2 horas: "
                f"${servicio.calcular_costo(2):,.2f}"
            )
        return "Cálculos realizados correctamente."

    ejecutar_operacion(
        "15. Demostración de polimorfismo",
        calcular_servicios
    )

    # Resumen final del sistema
    print("\n" + "=" * 50)
    print("RESUMEN FINAL DEL SISTEMA")
    print("=" * 50)

    print(f"Clientes registrados: {len(clientes)}")
    print(f"Servicios registrados: {len(servicios)}")
    print(f"Reservas registradas: {len(reservas)}")

    for reserva in reservas:
        print(reserva.describir())

    registrar_evento("Finalización del sistema Software FJ")
    print("\nSistema finalizado correctamente.")


if __name__ == "__main__":
    main()
