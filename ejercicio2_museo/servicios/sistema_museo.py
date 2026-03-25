"""
Módulo de servicios para Museo - Sistema Museo
"""

from modelos.catalogo_museo import CatalogoMuseo, Sala
from modelos.obra_arte import ObraArte
from modelos.restauracion import Restauracion
from modelos.cesion import Cesion, MuseoColaborador
from modelos.usuario import Director, RestauradorJefe, EncargadoCatalogo, Visitante
from servicios.servicio_autenticacion import ServicioAutenticacion
from datetime import datetime
from collections import deque


class SistemaMuseo:
    """
    Clase principal para coordinar el sistema del museo.
    Aplica bajo acoplamiento y alta cohesión.
    """
    def __init__(self):
        self._catalogo = CatalogoMuseo()
        self._autenticacion = ServicioAutenticacion()
        self._restauraciones = []
        self._cesiones = {}
        self._cola_espera_cesiones = {}  # Cola de espera por obra

    def registrar_usuario(self, usuario):
        self._autenticacion.registrar_usuario(usuario)

    def autenticar_usuario(self, email, contrasena):
        return self._autenticacion.autenticar(email, contrasena)

    def agregar_obra_catalogo(self, obra: ObraArte):
        self._catalogo.agregar_obra(obra)

    def consultar_obras(self):
        return self._catalogo.consultar_obras()

    def agregar_sala(self, sala: Sala):
        self._catalogo.agregar_sala(sala)

    def consultar_obras_por_sala(self, sala: Sala):
        return self._catalogo.consultar_obras_por_sala(sala)

    def consultar_valoracion_total(self):
        return self._catalogo.consultar_valoracion_total()

    def iniciar_restauracion(self, obra: ObraArte, descripcion: str):
        obra.iniciar_restauracion()
        restauracion = Restauracion(obra, datetime.now(), descripcion)
        self._restauraciones.append(restauracion)
        return restauracion

    def finalizar_restauracion(self, restauracion: Restauracion):
        restauracion.finalizar()

    def consultar_historial_restauraciones(self, obra: ObraArte):
        historial = [r for r in self._restauraciones if r.obra == obra]
        return sorted(historial, key=lambda r: r.fecha_inicio, reverse=True)

    def verificar_restauraciones_pendientes(self):
        obras_pendientes = []
        for obra in self._catalogo.consultar_obras():
            if obra.necesita_restauracion() and not obra.en_restauracion:
                obras_pendientes.append(obra)
        return obras_pendientes

    def solicitar_cesion(self, obra: ObraArte, museo_destino: MuseoColaborador,
                        importe: float, fecha_inicio: datetime, fecha_fin: datetime):
        if obra.titulo in self._cesiones and self._cesiones[obra.titulo].activa:
            # Agregar a cola de espera
            if obra.titulo not in self._cola_espera_cesiones:
                self._cola_espera_cesiones[obra.titulo] = deque()
            self._cola_espera_cesiones[obra.titulo].append((museo_destino, importe, fecha_inicio, fecha_fin))
            return None  # En cola
        else:
            cesion = Cesion(obra, museo_destino, importe, fecha_inicio, fecha_fin)
            self._cesiones[obra.titulo] = cesion
            return cesion

    def finalizar_cesion(self, obra: ObraArte):
        if obra.titulo in self._cesiones:
            self._cesiones[obra.titulo].finalizar()
            # Procesar siguiente en cola
            if obra.titulo in self._cola_espera_cesiones and self._cola_espera_cesiones[obra.titulo]:
                siguiente = self._cola_espera_cesiones[obra.titulo].popleft()
                museo, importe, inicio, fin = siguiente
                cesion = Cesion(obra, museo, importe, inicio, fin)
                self._cesiones[obra.titulo] = cesion
                return cesion
        return None

    def consultar_cesiones_activas(self):
        return [cesion for cesion in self._cesiones.values() if cesion.activa]

    def consultar_obras_disponibles(self, visitante: Visitante):
        if isinstance(visitante, Visitante):
            obras_disponibles = []
            for obra in self._catalogo.consultar_obras():
                if obra.titulo not in self._cesiones or not self._cesiones[obra.titulo].activa:
                    obras_disponibles.append(obra)
            return obras_disponibles
        return []