"""
Módulo de modelos para TeleVentas - Queja
"""

from datetime import datetime


class Queja:
    """
    Clase para representar una queja.
    Aplica encapsulamiento.
    """
    def __init__(self, cliente, descripcion: str):
        self._cliente = cliente
        self._descripcion = descripcion
        self._fecha = datetime.now()
        self._resuelta = False

    @property
    def cliente(self):
        return self._cliente

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def fecha(self):
        return self._fecha

    @property
    def resuelta(self):
        return self._resuelta

    def resolver(self):
        self._resuelta = True