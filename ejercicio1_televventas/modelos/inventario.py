"""
Módulo de modelos para TeleVentas - Inventario
"""

from .producto import Producto


class Inventario:
    """
    Clase para gestionar el inventario de productos.
    Aplica bajo acoplamiento y encapsulamiento.
    """
    def __init__(self):
        self._stock = {}  # Diccionario para stock por ID de producto

    def actualizar_stock(self, id_producto: str, cantidad: int):
        if id_producto in self._stock:
            self._stock[id_producto] += cantidad
        else:
            self._stock[id_producto] = cantidad

    def consultar_disponibilidad(self, id_producto: str) -> int:
        return self._stock.get(id_producto, 0)

    def reducir_stock(self, id_producto: str, cantidad: int):
        if self.consultar_disponibilidad(id_producto) >= cantidad:
            self._stock[id_producto] -= cantidad
        else:
            raise ValueError("Stock insuficiente")