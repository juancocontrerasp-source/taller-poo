"""
Módulo de datos para Museo - Datos de ejemplo
"""

from modelos.obra_arte import Cuadro, Escultura, OtroObjeto
from modelos.usuario import Director, RestauradorJefe, EncargadoCatalogo, Visitante
from modelos.catalogo_museo import Sala
from modelos.cesion import MuseoColaborador
from datetime import datetime


def crear_datos_ejemplo(sistema):
    # Obras de arte
    cuadro1 = Cuadro("La Mona Lisa", "Leonardo da Vinci", "Renacimiento", 1000000.0,
                    datetime(1503, 1, 1), datetime(2020, 1, 1), "Óleo sobre tabla")
    escultura1 = Escultura("David", "Miguel Ángel", "Renacimiento", 500000.0,
                          datetime(1504, 1, 1), datetime(2020, 1, 1), "Mármol")
    otro1 = OtroObjeto("Reloj de bolsillo", "Desconocido", "Siglo XIX", 1000.0,
                      datetime(1850, 1, 1), datetime(2020, 1, 1), "Oro y esmalte")

    sistema.agregar_obra_catalogo(cuadro1)
    sistema.agregar_obra_catalogo(escultura1)
    sistema.agregar_obra_catalogo(otro1)

    # Salas
    sala1 = Sala("Sala Renacimiento", "Obras del periodo renacentista")
    sala1.agregar_obra(cuadro1)
    sala1.agregar_obra(escultura1)
    sistema.agregar_sala(sala1)

    sala2 = Sala("Sala Objetos", "Objetos históricos diversos")
    sala2.agregar_obra(otro1)
    sistema.agregar_sala(sala2)

    # Usuarios
    director = Director("Dr. Ana García", "director@museo.com", "pass123")
    restaurador = RestauradorJefe("Carlos López", "restaurador@museo.com", "pass456")
    encargado = EncargadoCatalogo("María Rodríguez", "encargado@museo.com", "pass789")
    visitante = Visitante("Juan Pérez", "visitante@email.com", "visit123")

    sistema.registrar_usuario(director)
    sistema.registrar_usuario(restaurador)
    sistema.registrar_usuario(encargado)
    sistema.registrar_usuario(visitante)

    # Museos colaboradores
    museo_colaborador = MuseoColaborador("Museo del Prado", "España")

    return director, restaurador, encargado, visitante, museo_colaborador