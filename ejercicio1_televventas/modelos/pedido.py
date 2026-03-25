"""
Módulo de modelos para TeleVentas - Pedido, Empaque y Empresa de Transporte
"""

from .orden_compra import OrdenCompra
from datetime import datetime


class Pedido:
    """
    Clase para representar un pedido.
    Aplica composición.
    """
    def __init__(self, orden: OrdenCompra):
        self._orden = orden
        self._fecha_creacion = datetime.now()
        self._empacado = False
        self._enviado = False

    @property
    def orden(self):
        return self._orden

    @property
    def fecha_creacion(self):
        return self._fecha_creacion

    @property
    def empacado(self):
        return self._empacado

    @property
    def enviado(self):
        return self._enviado

    def marcar_empacado(self):
        self._empacado = True

    def marcar_enviado(self):
        self._enviado = True


class Empaque:
    """
    Clase para representar el empaque de un pedido.
    """
    def __init__(self, pedido: Pedido, tipo_empaque: str):
        self._pedido = pedido
        self._tipo_empaque = tipo_empaque

    @property
    def pedido(self):
        return self._pedido

    @property
    def tipo_empaque(self):
        return self._tipo_empaque


class EmpresaTransporte:
    """
    Clase para representar una empresa de transporte.
    """
    def __init__(self, nombre: str, costo_por_kg: float):
        self._nombre = nombre
        self._costo_por_kg = costo_por_kg

    @property
    def nombre(self):
        return self._nombre

    @property
    def costo_por_kg(self):
        return self._costo_por_kg

    def calcular_costo_envio(self, peso: float) -> float:
        return self._costo_por_kg * peso