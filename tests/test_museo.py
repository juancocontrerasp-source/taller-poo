"""
Pruebas unitarias para el Ejercicio 2: Sistema de Museo
"""
from datetime import datetime, timedelta
import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ejercicio2_museo'))

from modelos.obra_arte import Cuadro, Escultura, OtroObjeto
from modelos.usuario import Director, RestauradorJefe, EncargadoCatalogo, Visitante
from modelos.catalogo_museo import CatalogoMuseo, Sala
from modelos.restauracion import Restauracion
from modelos.cesion import Cesion, MuseoColaborador
from servicios.sistema_museo import SistemaMuseo
from servicios.servicio_autenticacion import ServicioAutenticacion


class TestMuseo(unittest.TestCase):
    """Pruebas para el sistema de Museo"""

    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.sistema = SistemaMuseo()
        self.cuadro = Cuadro("La Mona Lisa", "Leonardo da Vinci", "Renacimiento", 1000000.0,
                            datetime(1503, 1, 1), datetime(2020, 1, 1), "Óleo sobre tabla")
        self.escultura = Escultura("David", "Miguel Ángel", "Renacimiento", 500000.0,
                                  datetime(1504, 1, 1), datetime(2020, 1, 1), "Mármol")
        self.otro = OtroObjeto("Reloj", "Desconocido", "Siglo XIX", 1000.0,
                              datetime(1850, 1, 1), datetime(2020, 1, 1), "Oro y esmalte")

        self.director = Director("Dr. Ana García", "director@museo.com", "pass123")
        self.restaurador = RestauradorJefe("Carlos López", "restaurador@museo.com", "pass456")
        self.encargado = EncargadoCatalogo("María Rodríguez", "encargado@museo.com", "pass789")
        self.visitante = Visitante("Juan Pérez", "visitante@email.com", "visit123")

        self.sala = Sala("Sala Renacimiento", "Obras del periodo renacentista")
        self.museo_colab = MuseoColaborador("Museo del Prado", "España")

    def test_registrar_usuario(self):
        """Prueba registrar usuario"""
        self.sistema.registrar_usuario(self.director)
        usuario = self.sistema.autenticar_usuario("director@museo.com", "pass123")
        self.assertEqual(usuario.nombre, "Dr. Ana García")
        self.assertEqual(usuario.obtener_rol(), "Director")

    def test_autenticar_usuario_correcto(self):
        """Prueba autenticar usuario con credenciales correctas"""
        self.sistema.registrar_usuario(self.visitante)
        usuario = self.sistema.autenticar_usuario("visitante@email.com", "visit123")
        self.assertEqual(usuario, self.visitante)

    def test_autenticar_usuario_incorrecto(self):
        """Prueba autenticar usuario con credenciales incorrectas"""
        self.sistema.registrar_usuario(self.visitante)
        with self.assertRaises(ValueError):
            self.sistema.autenticar_usuario("visitante@email.com", "wrongpass")

    def test_agregar_obra_catalogo(self):
        """Prueba agregar obra al catálogo"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        obras = self.sistema.consultar_obras()
        self.assertEqual(len(obras), 1)
        self.assertEqual(obras[0].titulo, "La Mona Lisa")

    def test_consultar_obras(self):
        """Prueba consultar todas las obras"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        self.sistema.agregar_obra_catalogo(self.escultura)
        obras = self.sistema.consultar_obras()
        self.assertEqual(len(obras), 2)
        titulos = [obra.titulo for obra in obras]
        self.assertIn("La Mona Lisa", titulos)
        self.assertIn("David", titulos)

    def test_agregar_sala(self):
        """Prueba agregar sala al museo"""
        self.sistema.agregar_sala(self.sala)
        salas = self.sistema._catalogo.obtener_salas()  # Acceso para prueba
        self.assertEqual(len(salas), 1)
        self.assertEqual(salas[0].nombre, "Sala Renacimiento")

    def test_consultar_obras_por_sala(self):
        """Prueba consultar obras por sala"""
        self.sala.agregar_obra(self.cuadro)
        self.sala.agregar_obra(self.escultura)
        self.sistema.agregar_sala(self.sala)

        obras_sala = self.sistema.consultar_obras_por_sala(self.sala)
        self.assertEqual(len(obras_sala), 2)
        titulos = [obra.titulo for obra in obras_sala]
        self.assertIn("La Mona Lisa", titulos)
        self.assertIn("David", titulos)

    def test_consultar_valoracion_total(self):
        """Prueba consultar valoración total del museo"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        self.sistema.agregar_obra_catalogo(self.escultura)
        self.sistema.agregar_obra_catalogo(self.otro)

        total = self.sistema.consultar_valoracion_total()
        self.assertEqual(total, 1501000.0)  # 1000000 + 500000 + 1000

    def test_iniciar_restauracion(self):
        """Prueba iniciar restauración"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        restauracion = self.sistema.iniciar_restauracion(self.cuadro, "Limpieza general")

        self.assertEqual(restauracion.obra, self.cuadro)
        self.assertEqual(restauracion.descripcion, "Limpieza general")
        self.assertTrue(self.cuadro.en_restauracion)

    def test_finalizar_restauracion(self):
        """Prueba finalizar restauración"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        restauracion = self.sistema.iniciar_restauracion(self.cuadro, "Limpieza general")

        self.sistema.finalizar_restauracion(restauracion)
        self.assertFalse(self.cuadro.en_restauracion)
        self.assertIsNotNone(self.cuadro.fecha_ultima_restauracion)

    def test_consultar_historial_restauraciones(self):
        """Prueba consultar historial de restauraciones"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        rest1 = self.sistema.iniciar_restauracion(self.cuadro, "Limpieza 1")
        self.sistema.finalizar_restauracion(rest1)
        rest2 = self.sistema.iniciar_restauracion(self.cuadro, "Limpieza 2")
        self.sistema.finalizar_restauracion(rest2)

        historial = self.sistema.consultar_historial_restauraciones(self.cuadro)
        self.assertEqual(len(historial), 2)
        # Verificar orden descendente por fecha
        self.assertEqual(historial[0].descripcion, "Limpieza 2")
        self.assertEqual(historial[1].descripcion, "Limpieza 1")

    def test_verificar_restauraciones_pendientes(self):
        """Prueba verificar obras que necesitan restauración"""
        # Obra nueva sin restauración
        self.sistema.agregar_obra_catalogo(self.cuadro)
        pendientes = self.sistema.verificar_restauraciones_pendientes()
        self.assertEqual(len(pendientes), 1)
        self.assertEqual(pendientes[0], self.cuadro)

    def test_verificar_restauraciones_no_pendientes(self):
        """Prueba que obra recientemente restaurada no necesita restauración"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        # Simular restauración reciente
        self.cuadro._fecha_ultima_restauracion = datetime.now() - timedelta(days=100)  # Menos de 5 años
        pendientes = self.sistema.verificar_restauraciones_pendientes()
        self.assertEqual(len(pendientes), 0)

    def test_solicitar_cesion_disponible(self):
        """Prueba solicitar cesión de obra disponible"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        fecha_inicio = datetime.now() + timedelta(days=30)
        fecha_fin = fecha_inicio + timedelta(days=90)

        cesion = self.sistema.solicitar_cesion(self.cuadro, self.museo_colab, 50000.0,
                                             fecha_inicio, fecha_fin)
        self.assertIsNotNone(cesion)
        self.assertEqual(cesion.obra, self.cuadro)
        self.assertEqual(cesion.museo_destino, self.museo_colab)
        self.assertTrue(cesion.activa)

    def test_solicitar_cesion_en_cola(self):
        """Prueba solicitar cesión de obra ya cedida (cola de espera)"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        fecha_inicio = datetime.now() + timedelta(days=30)
        fecha_fin = fecha_inicio + timedelta(days=90)

        # Primera cesión
        cesion1 = self.sistema.solicitar_cesion(self.cuadro, self.museo_colab, 50000.0,
                                              fecha_inicio, fecha_fin)
        self.assertIsNotNone(cesion1)

        # Segunda cesión (debe ir a cola)
        museo_colab2 = MuseoColaborador("Museo Metropolitano", "EEUU")
        cesion2 = self.sistema.solicitar_cesion(self.cuadro, museo_colab2, 60000.0,
                                              fecha_inicio, fecha_fin)
        self.assertIsNone(cesion2)  # En cola

    def test_finalizar_cesion_procesar_cola(self):
        """Prueba finalizar cesión y procesar siguiente en cola"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        fecha_inicio = datetime.now() + timedelta(days=30)
        fecha_fin = fecha_inicio + timedelta(days=90)

        # Primera cesión
        cesion1 = self.sistema.solicitar_cesion(self.cuadro, self.museo_colab, 50000.0,
                                              fecha_inicio, fecha_fin)

        # Segunda solicitud (cola)
        museo_colab2 = MuseoColaborador("Museo Metropolitano", "EEUU")
        self.sistema.solicitar_cesion(self.cuadro, museo_colab2, 60000.0,
                                    fecha_inicio, fecha_fin)

        # Finalizar primera cesión
        siguiente_cesion = self.sistema.finalizar_cesion(self.cuadro)
        self.assertIsNotNone(siguiente_cesion)
        self.assertEqual(siguiente_cesion.museo_destino.nombre, "Museo Metropolitano")

    def test_consultar_cesiones_activas(self):
        """Prueba consultar cesiones activas"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        self.sistema.agregar_obra_catalogo(self.escultura)

        fecha_inicio = datetime.now() + timedelta(days=30)
        fecha_fin = fecha_inicio + timedelta(days=90)

        self.sistema.solicitar_cesion(self.cuadro, self.museo_colab, 50000.0,
                                    fecha_inicio, fecha_fin)

        cesiones_activas = self.sistema.consultar_cesiones_activas()
        self.assertEqual(len(cesiones_activas), 1)
        self.assertEqual(cesiones_activas[0].obra, self.cuadro)

    def test_consultar_obras_disponibles_visitante(self):
        """Prueba consultar obras disponibles para visitante"""
        self.sistema.registrar_usuario(self.visitante)
        self.sistema.agregar_obra_catalogo(self.cuadro)
        self.sistema.agregar_obra_catalogo(self.escultura)

        # Cedir una obra
        fecha_inicio = datetime.now() + timedelta(days=30)
        fecha_fin = fecha_inicio + timedelta(days=90)
        self.sistema.solicitar_cesion(self.cuadro, self.museo_colab, 50000.0,
                                    fecha_inicio, fecha_fin)

        obras_disponibles = self.sistema.consultar_obras_disponibles(self.visitante)
        self.assertEqual(len(obras_disponibles), 1)
        self.assertEqual(obras_disponibles[0].titulo, "David")  # Solo la no cedida

    def test_consultar_obras_disponibles_no_visitante(self):
        """Prueba que no visitante no puede consultar obras disponibles"""
        self.sistema.agregar_obra_catalogo(self.cuadro)
        obras_disponibles = self.sistema.consultar_obras_disponibles(self.director)
        self.assertEqual(len(obras_disponibles), 0)

    def test_obtener_tipo_polimorfismo(self):
        """Prueba polimorfismo en obtener_tipo()"""
        self.assertEqual(self.cuadro.obtener_tipo(), "Cuadro")
        self.assertEqual(self.escultura.obtener_tipo(), "Escultura")
        self.assertEqual(self.otro.obtener_tipo(), "Otro Objeto")

    def test_obtener_rol_polimorfismo(self):
        """Prueba polimorfismo en obtener_rol()"""
        self.assertEqual(self.director.obtener_rol(), "Director")
        self.assertEqual(self.restaurador.obtener_rol(), "Restaurador Jefe")
        self.assertEqual(self.encargado.obtener_rol(), "Encargado de Catálogo")
        self.assertEqual(self.visitante.obtener_rol(), "Visitante")


if __name__ == '__main__':
    unittest.main()