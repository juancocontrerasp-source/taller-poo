"""
Módulo de modelos para TeleVentas - Persona y especializaciones
"""

from abc import ABC, abstractmethod


class Persona(ABC):
    """
    Clase base abstracta para representar una persona en el sistema TeleVentas.
    Aplica encapsulamiento y abstracción.
    """
    def __init__(self, nombre: str, email: str, telefono: str):
        self._nombre = nombre  # Encapsulamiento con propiedad privada
        self._email = email
        self._telefono = telefono

    @property
    def nombre(self):
        return self._nombre

    @property
    def email(self):
        return self._email

    @property
    def telefono(self):
        return self._telefono

    @abstractmethod
    def obtener_rol(self) -> str:
        """Método abstracto para obtener el rol de la persona. Polimorfismo."""
        pass


class Cliente(Persona):
    """
    Especialización de Persona para clientes.
    Aplica herencia y especialización.
    """
    def __init__(self, nombre: str, email: str, telefono: str, direccion: str):
        super().__init__(nombre, email, telefono)
        self._direccion = direccion

    @property
    def direccion(self):
        return self._direccion

    def obtener_rol(self) -> str:
        return "Cliente"


class AgenteDeposito(Persona):
    """
    Especialización de Persona para agentes de depósito.
    """
    def __init__(self, nombre: str, email: str, telefono: str, id_agente: str):
        super().__init__(nombre, email, telefono)
        self._id_agente = id_agente

    @property
    def id_agente(self):
        return self._id_agente

    def obtener_rol(self) -> str:
        return "Agente de Depósito"


class GerenteRelaciones(Persona):
    """
    Especialización de Persona para gerentes de relaciones.
    """
    def __init__(self, nombre: str, email: str, telefono: str, departamento: str):
        super().__init__(nombre, email, telefono)
        self._departamento = departamento

    @property
    def departamento(self):
        return self._departamento

    def obtener_rol(self) -> str:
        return "Gerente de Relaciones"