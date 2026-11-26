
# ==========================================
# ENTIDADES Y CLIENTES - SOFTWARE FJ
# ==========================================

from abc import ABC, abstractmethod
from excepciones import DatoInvalidoError


class Entidad(ABC):

    def __init__(self, identificador):
        if not identificador or not str(identificador).strip():
            raise DatoInvalidoError(
                "El identificador es obligatorio."
            )

        self._identificador = str(identificador)

    @property
    def identificador(self):
        return self._identificador

    @abstractmethod
    def mostrar_informacion(self):
        pass


class Cliente(Entidad):

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)

        if not isinstance(nombre, str) or not nombre.strip():
            raise DatoInvalidoError(
                "El nombre no puede estar vacío."
            )

        if not isinstance(correo, str) or "@" not in correo or "." not in correo:
            raise DatoInvalidoError(
                "El correo electrónico no es válido."
            )

        if not isinstance(telefono, str):
            raise DatoInvalidoError(
                "El teléfono debe ser un texto numérico."
            )

        if not telefono.isdigit() or len(telefono) < 7:
            raise DatoInvalidoError(
                "El teléfono debe tener mínimo 7 dígitos."
            )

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
 