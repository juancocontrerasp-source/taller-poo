"""
Módulo de datos para TeleVentas - Datos de ejemplo
"""

from modelos.producto import Producto
from modelos.persona import Cliente, AgenteDeposito, GerenteRelaciones
from modelos.pedido import EmpresaTransporte


def crear_datos_ejemplo(servicio):
    # Productos
    producto1 = Producto("P001", "Laptop", "Laptop de 15 pulgadas", 1200.0, 10)
    producto2 = Producto("P002", "Mouse", "Mouse inalámbrico", 25.0, 50)
    servicio.agregar_producto_catalogo(producto1)
    servicio.agregar_producto_catalogo(producto2)

    # Empresas de transporte
    empresa1 = EmpresaTransporte("DHL", 5.0)
    empresa2 = EmpresaTransporte("FedEx", 4.5)
    servicio.agregar_empresa_transporte(empresa1)
    servicio.agregar_empresa_transporte(empresa2)

    # Personas
    cliente1 = Cliente("Juan Pérez", "juan@email.com", "123456789", "Calle 123")
    agente1 = AgenteDeposito("Ana López", "ana@email.com", "987654321", "A001")
    gerente1 = GerenteRelaciones("Carlos Ruiz", "carlos@email.com", "555666777", "Relaciones")

    return cliente1, agente1, gerente1