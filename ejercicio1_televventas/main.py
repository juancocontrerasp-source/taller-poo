"""
Programa principal para el Ejercicio 1: Sistema TeleVentas
"""

from servicios.servicio_televventas import ServicioTeleVentas
from modelos.metodo_pago import TarjetaCredito
from datos.datos_ejemplo import crear_datos_ejemplo


def main():
    # Inicializar servicio
    servicio = ServicioTeleVentas()

    # Cargar datos de ejemplo
    cliente, agente, gerente = crear_datos_ejemplo(servicio)

    print("=== Sistema TeleVentas ===")

    # Consultar catálogo
    print("\n1. Consultando catálogo:")
    catalogo = servicio.consultar_catalogo()
    for prod in catalogo:
        print(f"  - {prod}")

    # Consultar producto específico
    print("\n2. Consultando producto P001:")
    try:
        prod = servicio.consultar_producto("P001")
        print(f"  {prod.nombre}: {prod.descripcion} - ${prod.precio}")
    except ValueError as e:
        print(f"  Error: {e}")

    # Solicitar envío de catálogo
    print("\n3. Solicitando envío de catálogo:")
    servicio.solicitar_envio_catalogo(cliente)

    # Ingresar orden de compra
    print("\n4. Ingresando orden de compra:")
    items = [(catalogo[0], 2), (catalogo[1], 1)]  # 2 laptops, 1 mouse
    orden = servicio.ingresar_orden_compra(cliente, items)
    print(f"  Orden creada: {orden.id_orden}, Total: ${orden.calcular_total()}")

    # Procesar pago
    print("\n5. Procesando pago:")
    tarjeta = TarjetaCredito("Juan Pérez", "1234567890123456", "12/25", "123")
    if servicio.procesar_pago(orden, tarjeta):
        print("  Pago procesado exitosamente")
    else:
        print("  Error en el pago")

    # Presentar queja
    print("\n6. Presentando queja:")
    queja = servicio.presentar_queja(cliente, "Producto defectuoso")
    print(f"  Queja registrada: {queja.descripcion}")

    # Consultar órdenes confirmadas (agente)
    print("\n7. Consultando órdenes confirmadas (Agente):")
    ordenes_confirmadas = servicio.consultar_ordenes_confirmadas(agente)
    for ord in ordenes_confirmadas:
        print(f"  Orden: {ord.id_orden}")

    # Armar y empaquetar pedido
    print("\n8. Armando y empaquetando pedido:")
    pedido = servicio.armar_pedido(orden)
    empaque = servicio.empaquetar_pedido(pedido, "Caja estándar")
    print(f"  Pedido armado y empaquetado: {empaque.tipo_empaque}")

    # Seleccionar transporte y delegar entrega
    print("\n9. Seleccionando transporte y delegando entrega:")
    try:
        transporte = servicio.seleccionar_transporte("DHL")
        servicio.delegar_entrega(pedido, transporte)
    except ValueError as e:
        print(f"  Error: {e}")

    # Consultar disponibilidad
    print("\n10. Consultando disponibilidad de P001:")
    disp = servicio.consultar_disponibilidad("P001")
    print(f"  Disponibilidad: {disp} unidades")

    # Remitir quejas al gerente
    print("\n11. Remitiendo quejas al gerente:")
    quejas = servicio.remitir_quejas_gerente(gerente)
    for q in quejas:
        print(f"  Queja: {q.descripcion} - Resuelta: {q.resuelta}")


if __name__ == "__main__":
    main()