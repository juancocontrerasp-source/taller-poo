"""
Módulo de modelos para TeleVentas - Producto
"""


class Producto:
    """
    Clase para representar un producto en el catálogo.
    Aplica encapsulamiento y alta cohesión.
    """
    def __init__(self, id_producto: str, nombre: str, descripcion: str, precio: float, stock: int):
        self._id_producto = id_producto
        self._nombre = nombre
        self._descripcion = descripcion
        self._precio = precio
        self._stock = stock

    @property
    def id_producto(self):
        return self._id_producto

    @property
    def nombre(self):
        return self._nombre

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def precio(self):
        return self._precio

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, valor: int):
        if valor >= 0:
            self._stock = valor
        else:
            raise ValueError("El stock no puede ser negativo")

    def __str__(self):
        return f"{self._nombre} - ${self._precio}"