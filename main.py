
from abc import ABC, abstractmethod
from datetime import datetime
import logging


# =====================================================
# 1. CONFIGURACIÓN DEL SISTEMA DE REGISTRO
# =====================================================

logging.basicConfig(
    filename="software_fj.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


# =====================================================
# 2. EXCEPCIONES PERSONALIZADAS
# =====================================================

class ErrorSoftwareFJ(Exception):
    """Excepción general del sistema."""
    pass


class DatoInvalidoError(ErrorSoftwareFJ):
    pass


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    pass


class ReservaInvalidaError(ErrorSoftwareFJ):
    pass


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    pass


# =====================================================
# 3. CLASE ABSTRACTA ENTIDAD
# =====================================================

class Entidad(ABC):

    def __init__(self, identificador):
        if not identificador or not str(identificador).strip():
            raise DatoInvalidoError("El identificador es obligatorio.")

        self._identificador = str(identificador)

    @property
    def identificador(self):
        return self._identificador

    @abstractmethod
    def mostrar_informacion(self):
        pass


# =====================================================
# 4. CLASE CLIENTE
# =====================================================

class Cliente(Entidad):

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)

        if not nombre or not nombre.strip():
            raise DatoInvalidoError("El nombre no puede estar vacío.")

        if "@" not in correo or "." not in correo:
            raise DatoInvalidoError("El correo electrónico no es válido.")

        if not telefono.isdigit() or len(telefono) < 7:
            raise DatoInvalidoError("El teléfono debe tener mínimo 7 dígitos.")

        self.__nombre = nombre.strip()
        self.__correo = correo.strip()
        self.__telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    def mostrar_informacion(self):
        return (
            f"ID: {self.identificador} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"Teléfono: {self.telefono}"
        )


# =====================================================
# 5. CLASE ABSTRACTA SERVICIO
# =====================================================

class Servicio(ABC):

    def __init__(self, codigo, nombre, tarifa):
        if not codigo or not nombre:
            raise DatoInvalidoError("Código y nombre son obligatorios.")

        if not isinstance(tarifa, (int, float)) or tarifa <= 0:
            raise DatoInvalidoError("La tarifa debe ser mayor que cero.")

        self.codigo = codigo
        self.nombre = nombre
        self.tarifa = float(tarifa)
        self.disponible = True

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    @abstractmethod
    def validar_parametros(self, duracion):
        pass

    def aplicar_ajustes(self, costo, impuesto, descuento):
        if not 0 <= impuesto <= 100:
            raise DatoInvalidoError("Impuesto fuera del rango permitido.")

        if not 0 <= descuento <= 100:
            raise DatoInvalidoError("Descuento fuera del rango permitido.")

        return costo + (costo * impuesto / 100) - (costo * descuento / 100)


# =====================================================
# 6. SERVICIO DE RESERVA DE SALAS
# =====================================================

class ReservaSala(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise DatoInvalidoError("La duración debe ser positiva.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Reserva de sala: {self.nombre}"


# =====================================================
# 7. SERVICIO DE ALQUILER DE EQUIPOS
# =====================================================

class AlquilerEquipo(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise DatoInvalidoError("Las horas de alquiler deben ser positivas.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Alquiler de equipo: {self.nombre}"


# =====================================================
# 8. SERVICIO DE ASESORÍAS ESPECIALIZADAS
# =====================================================

class AsesoriaEspecializada(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise DatoInvalidoError("La duración de la asesoría debe ser positiva.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Asesoría especializada: {self.nombre}"


# =====================================================
# 9. CLASE RESERVA
# =====================================================

class Reserva(Entidad):

    def __init__(self, identificador, cliente, servicio, duracion):
        super().__init__(identificador)

        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError("Debe seleccionar un cliente válido.")

        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("Debe seleccionar un servicio válido.")

        servicio.validar_parametros(duracion)

        if not servicio.disponible:
            raise ServicioNoDisponibleError("El servicio no está disponible.")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"
        self.costo = 0

    def confirmar(self):
        if self.estado != "Pendiente":
            raise OperacionNoPermitidaError(
                "Solo se pueden confirmar reservas pendientes."
            )

        if not self.servicio.disponible:
            raise ServicioNoDisponibleError("El servicio no está disponible.")

        self.costo = self.servicio.calcular_costo(self.duracion)
        self.estado = "Confirmada"

        logging.info("Reserva %s confirmada.", self.identificador)

        return self.costo

    def cancelar(self):
        if self.estado != "Pendiente":
            raise OperacionNoPermitidaError(
                "Solo se pueden cancelar reservas pendientes."
            )

        self.estado = "Cancelada"
        logging.info("Reserva %s cancelada.", self.identificador)

    def procesar(self):
        try:
            costo = self.confirmar()
            print(f"Reserva procesada. Total: ${costo:,.2f}")
            return costo

        except ErrorSoftwareFJ as error:
            logging.exception("Error procesando reserva.")
            raise ReservaInvalidaError(
                "No fue posible procesar la reserva."
            ) from error

        finally:
            logging.info(
                "Finalizó el intento de procesamiento de reserva %s.",
                self.identificador
            )

    def mostrar_informacion(self):
        return (
            f"Reserva: {self.identificador} | "
            f"Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Duración: {self.duracion} | "
            f"Estado: {self.estado} | "
            f"Costo: ${self.costo:,.2f}"
        )


# =====================================================
# 10. CLASE PRINCIPAL DEL SISTEMA
# =====================================================

class SistemaSoftwareFJ:

    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def registrar_cliente(self, cliente):
        if not isinstance(cliente, Cliente):
            raise DatoInvalidoError("El objeto no es un cliente válido.")

        if any(c.identificador == cliente.identificador
               for c in self.clientes):
            raise DatoInvalidoError("El cliente ya está registrado.")

        self.clientes.append(cliente)
        logging.info("Cliente registrado: %s", cliente.nombre)

    def registrar_servicio(self, servicio):
        if not isinstance(servicio, Servicio):
            raise DatoInvalidoError("Servicio no válido.")

        if any(s.codigo == servicio.codigo for s in self.servicios):
            raise DatoInvalidoError("El servicio ya está registrado.")

        self.servicios.append(servicio)
        logging.info("Servicio registrado: %s", servicio.nombre)

    def crear_reserva(self, reserva):
        if not isinstance(reserva, Reserva):
            raise ReservaInvalidaError("Reserva no válida.")

        if any(r.identificador == reserva.identificador
               for r in self.reservas):
            raise ReservaInvalidaError("La reserva ya existe.")

        self.reservas.append(reserva)
        logging.info("Reserva creada: %s", reserva.identificador)

    def listar_clientes(self):
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def listar_servicios(self):
        for servicio in self.servicios:
            print(servicio.describir_servicio())

    def listar_reservas(self):
        for reserva in self.reservas:
            print(reserva.mostrar_informacion())


# =====================================================
# 11. PRUEBAS Y SIMULACIÓN DE OPERACIONES
# =====================================================

def ejecutar_pruebas():

    sistema = SistemaSoftwareFJ()

    print("\n====================================")
    print("       SISTEMA SOFTWARE FJ")
    print("====================================")

    def ejecutar_operacion(numero, descripcion, accion):
        print(f"\nOperación {numero}: {descripcion}")

        try:
            accion()
        except Exception as error:
            logging.exception(
                "Operación %s fallida: %s", numero, descripcion
            )
            print(f"Error controlado: {error}")
        else:
            print("Operación realizada correctamente.")
        finally:
            print("Fin de la operación.")

    # 1. Registro de cliente válido
    def op1():
        cliente1 = Cliente(
            "C001", "Carlos Pérez",
            "carlos@gmail.com", "3001234567"
        )
        sistema.registrar_cliente(cliente1)
        print(cliente1.mostrar_informacion())

    ejecutar_operacion(1, "Registro de cliente válido", op1)

    # 2. Registro de cliente inválido
    def op2():
        cliente = Cliente(
            "C002", "", "correoincorrecto", "123"
        )
        sistema.registrar_cliente(cliente)

    ejecutar_operacion(2, "Registro de cliente inválido", op2)

    # 3. Registro de segundo cliente válido
    def op3():
        cliente2 = Cliente(
            "C003", "María Gómez",
            "maria@gmail.com", "3109876543"
        )
        sistema.registrar_cliente(cliente2)

    ejecutar_operacion(3, "Registro de otro cliente", op3)

    # 4. Creación de servicio de salas
    def op4():
        sala = ReservaSala("S001", "Sala de reuniones", 50000)
        sistema.registrar_servicio(sala)

    ejecutar_operacion(4, "Creación de servicio de sala", op4)

    # 5. Creación de alquiler de equipos
    def op5():
        equipo = AlquilerEquipo("E001", "Proyector", 30000)
        sistema.registrar_servicio(equipo)

    ejecutar_operacion(5, "Creación de alquiler de equipos", op5)

    # 6. Creación de asesoría
    def op6():
        asesoria = AsesoriaEspecializada(
            "A001", "Asesoría informática", 80000
        )
        sistema.registrar_servicio(asesoria)

    ejecutar_operacion(6, "Creación de asesoría especializada", op6)

    # 7. Creación de servicio inválido
    def op7():
        servicio = ReservaSala("S002", "Sala inválida", -100)
        sistema.registrar_servicio(servicio)

    ejecutar_operacion(7, "Creación de servicio con tarifa inválida", op7)

    # 8. Creación de reserva correcta
    def op8():
        reserva = Reserva(
            "R001",
            sistema.clientes[0],
            sistema.servicios[0],
            2
        )
        sistema.crear_reserva(reserva)
        print(reserva.mostrar_informacion())

    ejecutar_operacion(8, "Creación de reserva correcta", op8)

    # 9. Confirmación de reserva
    def op9():
        reserva = sistema.reservas[0]
        reserva.procesar()

    ejecutar_operacion(9, "Confirmación de reserva", op9)

    # 10. Intento de cancelar reserva confirmada
    def op10():
        sistema.reservas[0].cancelar()

    ejecutar_operacion(10, "Cancelación no permitida", op10)

    # 11. Reserva con duración incorrecta
    def op11():
        reserva = Reserva(
            "R002",
            sistema.clientes[0],
            sistema.servicios[1],
            -5
        )
        sistema.crear_reserva(reserva)

    ejecutar_operacion(11, "Reserva con duración inválida", op11)

    # 12. Cálculo con impuesto y descuento
    def op12():
        servicio = sistema.servicios[0]
        costo = servicio.calcular_costo(2, 19, 10)
        print(f"Costo con impuesto y descuento: ${costo:,.2f}")

    ejecutar_operacion(12, "Cálculo de costo con ajustes", op12)

    # 13. Intento de usar un impuesto inválido
    def op13():
        costo = sistema.servicios[0].calcular_costo(2, 150, 0)
        print(costo)

    ejecutar_operacion(13, "Cálculo con impuesto inválido", op13)

    # 14. Listado general
    def op14():
        print("\n--- CLIENTES ---")
        sistema.listar_clientes()

        print("\n--- SERVICIOS ---")
        sistema.listar_servicios()

        print("\n--- RESERVAS ---")
        sistema.listar_reservas()

    ejecutar_operacion(14, "Consulta de información", op14)

    print("\n====================================")
    print("       FIN DE LAS PRUEBAS")
    print("====================================")
    print("El sistema continúa funcionando.")
    print("Los eventos y errores están en software_fj.log")


if __name__ == "__main__":
    ejecutar_pruebas()
