import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ejercicio1_televventas'))
from datetime import datetime, timedelta
from modelos.producto import Producto
from modelos.persona import Cliente, AgenteDeposito, GerenteRelaciones
from modelos.catalogo import Catalogo
from modelos.inventario import Inventario
from modelos.orden_compra import OrdenCompra, ItemOrden
from modelos.metodo_pago import TarjetaCredito
from modelos.queja import Queja
from modelos.pedido import Pedido, EmpresaTransporte
from servicios.servicio_televventas import ServicioTeleVentas


class TestTeleVentas(unittest.TestCase):
    """Pruebas para el sistema TeleVentas"""

    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.servicio = ServicioTeleVentas()
        self.producto1 = Producto("P001", "Laptop", "Laptop 15\"", 1200.0, 10)
        self.producto2 = Producto("P002", "Mouse", "Mouse inalámbrico", 25.0, 50)
        self.cliente = Cliente("Juan Pérez", "juan@email.com", "123456789", "Calle 123")
        self.agente = AgenteDeposito("Ana López", "ana@email.com", "987654321", "A001")
        self.gerente = GerenteRelaciones("Carlos Ruiz", "carlos@email.com", "555666777", "Relaciones")

    def test_agregar_producto_catalogo(self):
        """Prueba agregar producto al catálogo"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        catalogo = self.servicio.consultar_catalogo()
        self.assertEqual(len(catalogo), 1)
        self.assertEqual(catalogo[0].id_producto, "P001")

    def test_consultar_producto(self):
        """Prueba consultar producto específico"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        producto = self.servicio.consultar_producto("P001")
        self.assertEqual(producto.nombre, "Laptop")
        self.assertEqual(producto.precio, 1200.0)

    def test_consultar_producto_inexistente(self):
        """Prueba consultar producto que no existe"""
        with self.assertRaises(ValueError):
            self.servicio.consultar_producto("P999")

    def test_ingresar_orden_compra(self):
        """Prueba ingresar orden de compra"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        self.servicio.agregar_producto_catalogo(self.producto2)

        items = [(self.producto1, 2), (self.producto2, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        self.assertEqual(orden.cliente, self.cliente)
        self.assertEqual(len(orden.items), 2)
        self.assertEqual(orden.calcular_total(), 2425.0)  # 1200*2 + 25*1

    def test_procesar_pago_exitoso(self):
        """Prueba procesar pago exitoso"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        tarjeta = TarjetaCredito("Juan Pérez", "1234567890123456", "12/25", "123")
        resultado = self.servicio.procesar_pago(orden, tarjeta)

        self.assertTrue(resultado)
        self.assertTrue(orden.confirmada)

    def test_cancelar_orden_no_confirmada(self):
        """Prueba cancelar orden no confirmada"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        self.servicio.cancelar_orden(orden)
        self.assertEqual(len(orden.items), 0)

    def test_cancelar_orden_confirmada(self):
        """Prueba que no se puede cancelar orden confirmada"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        tarjeta = TarjetaCredito("Juan Pérez", "1234567890123456", "12/25", "123")
        self.servicio.procesar_pago(orden, tarjeta)

        with self.assertRaises(ValueError):
            self.servicio.cancelar_orden(orden)

    def test_presentar_queja(self):
        """Prueba presentar queja"""
        queja = self.servicio.presentar_queja(self.cliente, "Producto defectuoso")
        self.assertEqual(queja.cliente, self.cliente)
        self.assertEqual(queja.descripcion, "Producto defectuoso")
        self.assertFalse(queja.resuelta)

    def test_consultar_ordenes_confirmadas_agente(self):
        """Prueba consultar órdenes confirmadas por agente"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        tarjeta = TarjetaCredito("Juan Pérez", "1234567890123456", "12/25", "123")
        self.servicio.procesar_pago(orden, tarjeta)

        ordenes_confirmadas = self.servicio.consultar_ordenes_confirmadas(self.agente)
        self.assertEqual(len(ordenes_confirmadas), 1)
        self.assertEqual(ordenes_confirmadas[0], orden)

    def test_consultar_ordenes_confirmadas_no_agente(self):
        """Prueba que no agente no puede consultar órdenes"""
        ordenes = self.servicio.consultar_ordenes_confirmadas(self.cliente)
        self.assertEqual(len(ordenes), 0)

    def test_armar_pedido(self):
        """Prueba armar pedido desde orden"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)

        pedido = self.servicio.armar_pedido(orden)
        self.assertEqual(pedido.orden, orden)
        self.assertFalse(pedido.empacado)
        self.assertFalse(pedido.enviado)

    def test_empaquetar_pedido(self):
        """Prueba empaquetar pedido"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)
        pedido = self.servicio.armar_pedido(orden)

        empaque = self.servicio.empaquetar_pedido(pedido, "Caja estándar")
        self.assertEqual(empaque.pedido, pedido)
        self.assertEqual(empaque.tipo_empaque, "Caja estándar")
        self.assertTrue(pedido.empacado)

    def test_seleccionar_transporte(self):
        """Prueba seleccionar empresa de transporte"""
        empresa = EmpresaTransporte("DHL", 5.0)
        self.servicio.agregar_empresa_transporte(empresa)

        transporte = self.servicio.seleccionar_transporte("DHL")
        self.assertEqual(transporte, empresa)
        self.assertEqual(transporte.nombre, "DHL")

    def test_seleccionar_transporte_inexistente(self):
        """Prueba seleccionar transporte inexistente"""
        with self.assertRaises(ValueError):
            self.servicio.seleccionar_transporte("FedEx")

    def test_delegar_entrega(self):
        """Prueba delegar entrega"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        items = [(self.producto1, 1)]
        orden = self.servicio.ingresar_orden_compra(self.cliente, items)
        pedido = self.servicio.armar_pedido(orden)

        empresa = EmpresaTransporte("DHL", 5.0)
        self.servicio.agregar_empresa_transporte(empresa)
        transporte = self.servicio.seleccionar_transporte("DHL")

        self.servicio.delegar_entrega(pedido, transporte)
        self.assertTrue(pedido.enviado)

    def test_consultar_disponibilidad(self):
        """Prueba consultar disponibilidad de producto"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        disponibilidad = self.servicio.consultar_disponibilidad("P001")
        self.assertEqual(disponibilidad, 10)

    def test_actualizar_stock(self):
        """Prueba actualizar stock"""
        self.servicio.agregar_producto_catalogo(self.producto1)
        self.servicio.actualizar_stock("P001", 5)
        disponibilidad = self.servicio.consultar_disponibilidad("P001")
        self.assertEqual(disponibilidad, 15)  # 10 + 5

    def test_remitir_quejas_gerente(self):
        """Prueba remitir quejas al gerente"""
        queja = self.servicio.presentar_queja(self.cliente, "Producto defectuoso")
        quejas = self.servicio.remitir_quejas_gerente(self.gerente)
        self.assertEqual(len(quejas), 1)
        self.assertEqual(quejas[0], queja)

    def test_remitir_quejas_no_gerente(self):
        """Prueba que no gerente no puede ver quejas"""
        self.servicio.presentar_queja(self.cliente, "Producto defectuoso")
        quejas = self.servicio.remitir_quejas_gerente(self.cliente)
        self.assertEqual(len(quejas), 0)


if __name__ == '__main__':
    unittest.main()