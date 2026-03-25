"""
Módulo de modelos para Museo - Usuario y especializaciones
"""

from abc import ABC, abstractmethod


class Usuario(ABC):
    """
    Clase abstracta base para usuarios del sistema.
    Aplica abstracción.
    """
    def __init__(self, nombre: str, email: str, contrasena: str):
        self._nombre = nombre
        self._email = email
        self._contrasena = contrasena

    @property
    def nombre(self):
        return self._nombre

    @property
    def email(self):
        return self._email

    @property
    def contrasena(self):
        return self._contrasena

    @abstractmethod
    def obtener_rol(self) -> str:
        """Método abstracto para obtener el rol. Polimorfismo."""
        pass


class Director(Usuario):
    """
    Especialización de Usuario para directores.
    """
    def obtener_rol(self) -> str:
        return "Director"


class RestauradorJefe(Usuario):
    """
    Especialización de Usuario para restauradores jefe.
    """
    def obtener_rol(self) -> str:
        return "Restaurador Jefe"


class EncargadoCatalogo(Usuario):
    """
    Especialización de Usuario para encargados de catálogo.
    """
    def obtener_rol(self) -> str:
        return "Encargado de Catálogo"


class Visitante(Usuario):
    """
    Especialización de Usuario para visitantes.
    """
    def obtener_rol(self) -> str:
        return "Visitante"