
# ==========================================
# SERVICIOS - SOFTWARE FJ
# ==========================================

from abc import ABC, abstractmethod
from excepciones import DatoInvalidoError


class Servicio(ABC):

    def __init__(self, codigo, nombre, tarifa):
        if not codigo or not nombre:
            raise DatoInvalidoError(
                "El código y el nombre son obligatorios."
            )

        if not isinstance(tarifa, (int, float)) or isinstance(tarifa, bool) or tarifa <= 0:
            raise DatoInvalidoError(
                "La tarifa debe ser un número mayor que cero."
            )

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
            raise DatoInvalidoError(
                "El impuesto debe estar entre 0 y 100."
            )

        if not 0 <= descuento <= 100:
            raise DatoInvalidoError(
                "El descuento debe estar entre 0 y 100."
            )

        return costo + (costo * impuesto / 100) - (costo * descuento / 100)


class ReservaSala(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise DatoInvalidoError(
                "La duración de la sala debe ser positiva."
            )

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Reserva de sala: {self.nombre}"


class AlquilerEquipo(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise DatoInvalidoError(
                "La duración del alquiler debe ser positiva."
            )

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Alquiler de equipo: {self.nombre}"


class AsesoriaEspecializada(Servicio):

    def validar_parametros(self, duracion):
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise DatoInvalidoError(
                "La duración de la asesoría debe ser positiva."
            )

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        costo = self.tarifa * duracion
        return self.aplicar_ajustes(costo, impuesto, descuento)

    def describir_servicio(self):
        return f"Asesoría especializada: {self.nombre}"
