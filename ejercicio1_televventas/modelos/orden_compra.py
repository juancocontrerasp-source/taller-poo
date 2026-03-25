"""
Módulo de modelos para TeleVentas - Orden de Compra e Item de Orden
"""

from .producto import Producto
from datetime import datetime


class ItemOrden:
    """
    Clase para representar un ítem en una orden de compra.
    Aplica composición.
    """
    def __init__(self, producto: Producto, cantidad: int):
        self._producto = producto
        self._cantidad = cantidad

    @property
    def producto(self):
        return self._producto

    @property
    def cantidad(self):
        return self._cantidad

    def calcular_subtotal(self) -> float:
        return self._producto.precio * self._cantidad


class OrdenCompra:
    """
    Clase para representar una orden de compra.
    Aplica composición y encapsulamiento.
    """
    def __init__(self, cliente, id_orden: str):
        self._cliente = cliente
        self._id_orden = id_orden
        self._items = []  # Composición: contiene items
        self._fecha = datetime.now()
        self._confirmada = False

    @property
    def cliente(self):
        return self._cliente

    @property
    def id_orden(self):
        return self._id_orden

    @property
    def items(self):
        return self._items.copy()

    @property
    def fecha(self):
        return self._fecha

    @property
    def confirmada(self):
        return self._confirmada

    def agregar_item(self, item: ItemOrden):
        self._items.append(item)

    def calcular_total(self) -> float:
        return sum(item.calcular_subtotal() for item in self._items)

    def confirmar(self):
        self._confirmada = True

    def cancelar(self):
        if self._confirmada:
            raise ValueError("No se puede cancelar una orden confirmada")
        self._items.clear()