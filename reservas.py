
# ==========================================
# GESTIÓN DE RESERVAS - SOFTWARE FJ
# ==========================================

import logging

from entidades import Entidad, Cliente
from servicios import Servicio
from excepciones import (
    ReservaInvalidaError,
    ServicioNoDisponibleError,
    OperacionNoPermitidaError,
    ErrorSoftwareFJ
)


class Reserva(Entidad):

    def __init__(self, identificador, cliente, servicio, duracion):
        super().__init__(identificador)

        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError(
                "Debe seleccionar un cliente válido."
            )

        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError(
                "Debe seleccionar un servicio válido."
            )

        servicio.validar_parametros(duracion)

        if not servicio.disponible:
            raise ServicioNoDisponibleError(
                "El servicio no está disponible."
            )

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
            raise ServicioNoDisponibleError(
                "El servicio no está disponible."
            )

        self.costo = self.servicio.calcular_costo(self.duracion)
        self.estado = "Confirmada"

        logging.info(
            "Reserva %s confirmada correctamente.",
            self.identificador
        )

        return self.costo

    def cancelar(self):

        if self.estado != "Pendiente":
            raise OperacionNoPermitidaError(
                "Solo se pueden cancelar reservas pendientes."
            )

        self.estado = "Cancelada"

        logging.info(
            "Reserva %s cancelada.",
            self.identificador
        )

    def procesar(self):

        try:
            costo = self.confirmar()
            print(f"Reserva procesada. Total: ${costo:,.2f}")
            return costo

        except ErrorSoftwareFJ as error:
            logging.exception(
                "Error al procesar la reserva."
            )

            raise ReservaInvalidaError(
                "No fue posible procesar la reserva."
            ) from error

        finally:
            logging.info(
                "Finalizó el procesamiento de la reserva %s.",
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
