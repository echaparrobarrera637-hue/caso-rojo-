
# ==========================================
# EXCEPCIONES PERSONALIZADAS - SOFTWARE FJ
# ==========================================

class ErrorSoftwareFJ(Exception):
    """Excepción general del sistema Software FJ."""
    pass


class DatoInvalidoError(ErrorSoftwareFJ):
    """Se produce cuando un dato no cumple las validaciones."""
    pass


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """Se produce cuando un servicio no está disponible."""
    pass


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Se produce cuando una reserva tiene datos incorrectos."""
    pass


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    """Se produce cuando se intenta realizar una operación no permitida."""
    pass
