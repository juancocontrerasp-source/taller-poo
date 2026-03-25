"""
Módulo de modelos para Museo - Restauración
"""

from datetime import datetime


class Restauracion:
    """
    Clase para representar una restauración de obra de arte.
    Aplica encapsulamiento.
    """
    def __init__(self, obra, fecha_inicio: datetime, descripcion: str):
        self._obra = obra
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = None
        self._descripcion = descripcion

    @property
    def obra(self):
        return self._obra

    @property
    def fecha_inicio(self):
        return self._fecha_inicio

    @property
    def fecha_fin(self):
        return self._fecha_fin

    @property
    def descripcion(self):
        return self._descripcion

    def finalizar(self):
        self._fecha_fin = datetime.now()
        self._obra.finalizar_restauracion()