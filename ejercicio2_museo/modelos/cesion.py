"""
Módulo de modelos para Museo - Cesión
"""

from datetime import datetime


class MuseoColaborador:
    """
    Clase para representar un museo colaborador.
    """
    def __init__(self, nombre: str, pais: str):
        self._nombre = nombre
        self._pais = pais

    @property
    def nombre(self):
        return self._nombre

    @property
    def pais(self):
        return self._pais


class Cesion:
    """
    Clase para representar una cesión de obra a otro museo.
    Aplica composición.
    """
    def __init__(self, obra, museo_destino: MuseoColaborador, importe: float,
                 fecha_inicio: datetime, fecha_fin: datetime):
        self._obra = obra
        self._museo_destino = museo_destino
        self._importe = importe
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._activa = True

    @property
    def obra(self):
        return self._obra

    @property
    def museo_destino(self):
        return self._museo_destino

    @property
    def importe(self):
        return self._importe

    @property
    def fecha_inicio(self):
        return self._fecha_inicio

    @property
    def fecha_fin(self):
        return self._fecha_fin

    @property
    def activa(self):
        return self._activa

    def finalizar(self):
        self._activa = False