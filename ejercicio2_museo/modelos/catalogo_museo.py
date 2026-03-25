"""
Módulo de modelos para Museo - Catálogo y Sala
"""

from .obra_arte import ObraArte


class Sala:
    """
    Clase para representar una sala del museo.
    """
    def __init__(self, nombre: str, descripcion: str):
        self._nombre = nombre
        self._descripcion = descripcion
        self._obras = []  # Composición

    @property
    def nombre(self):
        return self._nombre

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def obras(self):
        return self._obras.copy()

    def agregar_obra(self, obra: ObraArte):
        self._obras.append(obra)

    def remover_obra(self, obra: ObraArte):
        self._obras.remove(obra)


class CatalogoMuseo:
    """
    Clase para gestionar el catálogo de obras del museo.
    Aplica composición y encapsulamiento.
    """
    def __init__(self):
        self._obras = []
        self._salas = []

    def agregar_obra(self, obra: ObraArte):
        self._obras.append(obra)

    def consultar_obras(self) -> list:
        return self._obras.copy()

    def consultar_obras_por_sala(self, sala: Sala) -> list:
        return sala.obras

    def consultar_valoracion_total(self) -> float:
        return sum(obra.valoracion for obra in self._obras)

    def agregar_sala(self, sala: Sala):
        self._salas.append(sala)

    def obtener_salas(self) -> list:
        return self._salas.copy()