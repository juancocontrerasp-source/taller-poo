"""
Módulo de servicios para TeleVentas - Servicio TeleVentas
"""

from modelos.catalogo import Catalogo
from modelos.inventario import Inventario
from modelos.orden_compra import OrdenCompra, ItemOrden
from modelos.metodo_pago import MetodoPago
from modelos.queja import Queja
from modelos.pedido import Pedido, Empaque, EmpresaTransporte
from modelos.persona import Cliente, AgenteDeposito, GerenteRelaciones


class ServicioTeleVentas:
    """
    Clase principal para coordinar el sistema TeleVentas.
    Aplica bajo acoplamiento y alta cohesión.
    """
    def __init__(self):
        self._catalogo = Catalogo()
        self._inventario = Inventario()
        self._ordenes = []
        self._quejas = []
        self._pedidos = []
        self._empresas_transporte = []

    def agregar_producto_catalogo(self, producto):
        self._catalogo.agregar_producto(producto)
        self._inventario.actualizar_stock(producto.id_producto, producto.stock)

    def consultar_catalogo(self):
        return self._catalogo.consultar_catalogo()

    def consultar_producto(self, id_producto):
        return self._catalogo.consultar_producto(id_producto)

    def solicitar_envio_catalogo(self, cliente):
        print(f"Enviando catálogo por correo a {cliente.email}")

    def ingresar_orden_compra(self, cliente, items):
        id_orden = f"ORD{len(self._ordenes) + 1}"
        orden = OrdenCompra(cliente, id_orden)
        for producto, cantidad in items:
            item = ItemOrden(producto, cantidad)
            orden.agregar_item(item)
        self._ordenes.append(orden)
        return orden

    def procesar_pago(self, orden, metodo_pago):
        if metodo_pago.procesar_pago(orden.calcular_total()):
            orden.confirmar()
            return True
        return False

    def presentar_queja(self, cliente, descripcion):
        queja = Queja(cliente, descripcion)
        self._quejas.append(queja)
        return queja

    def cancelar_orden(self, orden):
        orden.cancelar()

    def consultar_ordenes_confirmadas(self, agente):
        if isinstance(agente, AgenteDeposito):
            return [orden for orden in self._ordenes if orden.confirmada]
        return []

    def armar_pedido(self, orden):
        pedido = Pedido(orden)
        self._pedidos.append(pedido)
        return pedido

    def empaquetar_pedido(self, pedido, tipo_empaque):
        empaque = Empaque(pedido, tipo_empaque)
        pedido.marcar_empacado()
        return empaque

    def seleccionar_transporte(self, nombre_empresa):
        for empresa in self._empresas_transporte:
            if empresa.nombre == nombre_empresa:
                return empresa
        raise ValueError("Empresa no encontrada")

    def delegar_entrega(self, pedido, empresa):
        pedido.marcar_enviado()
        print(f"Pedido {pedido.orden.id_orden} enviado con {empresa.nombre}")

    def consultar_disponibilidad(self, id_producto):
        return self._inventario.consultar_disponibilidad(id_producto)

    def actualizar_stock(self, id_producto, cantidad):
        self._inventario.actualizar_stock(id_producto, cantidad)

    def remitir_quejas_gerente(self, gerente):
        if isinstance(gerente, GerenteRelaciones):
            return self._quejas
        return []

    def agregar_empresa_transporte(self, empresa):
        self._empresas_transporte.append(empresa)