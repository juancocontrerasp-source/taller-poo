"""
Módulo de modelos para TeleVentas - Método de Pago
"""

from abc import ABC, abstractmethod


class MetodoPago(ABC):
    """
    Clase abstracta para métodos de pago.
    Aplica abstracción y polimorfismo.
    """
    def __init__(self, titular: str):
        self._titular = titular

    @property
    def titular(self):
        return self._titular

    @abstractmethod
    def procesar_pago(self, monto: float) -> bool:
        """Método abstracto para procesar el pago."""
        pass


class TarjetaCredito(MetodoPago):
    """
    Especialización de MetodoPago para tarjeta de crédito.
    Aplica herencia y especialización.
    """
    def __init__(self, titular: str, numero: str, fecha_vencimiento: str, cvv: str):
        super().__init__(titular)
        self._numero = numero
        self._fecha_vencimiento = fecha_vencimiento
        self._cvv = cvv

    @property
    def numero(self):
        return self._numero

    @property
    def fecha_vencimiento(self):
        return self._fecha_vencimiento

    @property
    def cvv(self):
        return self._cvv

    def procesar_pago(self, monto: float) -> bool:
        # Simulación de procesamiento de pago
        print(f"Procesando pago de ${monto} con tarjeta {self._numero[-4:]}")
        return True  # Asumir éxito