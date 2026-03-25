"""
Módulo de modelos para Museo - Obra de Arte y especializaciones
"""

from abc import ABC, abstractmethod
from datetime import datetime


class ObraArte(ABC):
    """
    Clase abstracta base para obras de arte.
    Aplica abstracción y encapsulamiento.
    """
    def __init__(self, titulo: str, autor: str, periodo: str, valoracion: float,
                 fecha_creacion: datetime, fecha_entrada: datetime):
        self._titulo = titulo
        self._autor = autor
        self._periodo = periodo
        self._valoracion = valoracion
        self._fecha_creacion = fecha_creacion
        self._fecha_entrada = fecha_entrada
        self._en_restauracion = False
        self._fecha_ultima_restauracion = None

    @property
    def titulo(self):
        return self._titulo

    @property
    def autor(self):
        return self._autor

    @property
    def periodo(self):
        return self._periodo

    @property
    def valoracion(self):
        return self._valoracion

    @property
    def fecha_creacion(self):
        return self._fecha_creacion

    @property
    def fecha_entrada(self):
        return self._fecha_entrada

    @property
    def en_restauracion(self):
        return self._en_restauracion

    @property
    def fecha_ultima_restauracion(self):
        return self._fecha_ultima_restauracion

    def iniciar_restauracion(self):
        self._en_restauracion = True

    def finalizar_restauracion(self):
        self._en_restauracion = False
        self._fecha_ultima_restauracion = datetime.now()

    def necesita_restauracion(self) -> bool:
        if self._fecha_ultima_restauracion is None:
            return True
        return (datetime.now() - self._fecha_ultima_restauracion).days >= 1825  # 5 años

    @abstractmethod
    def obtener_tipo(self) -> str:
        """Método abstracto para obtener el tipo de obra. Polimorfismo."""
        pass


class Cuadro(ObraArte):
    """
    Especialización de ObraArte para cuadros.
    Aplica herencia y especialización.
    """
    def __init__(self, titulo: str, autor: str, periodo: str, valoracion: float,
                 fecha_creacion: datetime, fecha_entrada: datetime, tecnica: str):
        super().__init__(titulo, autor, periodo, valoracion, fecha_creacion, fecha_entrada)
        self._tecnica = tecnica

    @property
    def tecnica(self):
        return self._tecnica

    def obtener_tipo(self) -> str:
        return "Cuadro"


class Escultura(ObraArte):
    """
    Especialización de ObraArte para esculturas.
    """
    def __init__(self, titulo: str, autor: str, periodo: str, valoracion: float,
                 fecha_creacion: datetime, fecha_entrada: datetime, material: str):
        super().__init__(titulo, autor, periodo, valoracion, fecha_creacion, fecha_entrada)
        self._material = material

    @property
    def material(self):
        return self._material

    def obtener_tipo(self) -> str:
        return "Escultura"


class OtroObjeto(ObraArte):
    """
    Especialización de ObraArte para otros objetos.
    """
    def __init__(self, titulo: str, autor: str, periodo: str, valoracion: float,
                 fecha_creacion: datetime, fecha_entrada: datetime, descripcion: str):
        super().__init__(titulo, autor, periodo, valoracion, fecha_creacion, fecha_entrada)
        self._descripcion = descripcion

    @property
    def descripcion(self):
        return self._descripcion

    def obtener_tipo(self) -> str:
        return "Otro Objeto"