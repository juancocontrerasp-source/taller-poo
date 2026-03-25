"""
Módulo de modelos para TeleVentas - Catálogo
"""

from .producto import Producto


class Catalogo:
    """
    Clase para gestionar el catálogo de productos.
    Aplica composición y encapsulamiento.
    """
    def __init__(self):
        self._productos = []  # Composición: contiene productos

    def agregar_producto(self, producto: Producto):
        self._productos.append(producto)

    def consultar_catalogo(self) -> list:
        return self._productos.copy()

    def consultar_producto(self, id_producto: str) -> Producto:
        for producto in self._productos:
            if producto.id_producto == id_producto:
                return producto
        raise ValueError(f"Producto con ID {id_producto} no encontrado")

    def __len__(self):
        return len(self._productos)