# Ejercicio 1: Sistema TeleVentas

## Descripción
Este ejercicio implementa un sistema de TeleVentas orientado a objetos que permite gestionar productos, órdenes de compra, pagos, quejas y logística de entrega.

## Funcionalidades
- Consultar catálogo de productos
- Consultar información específica de un producto
- Solicitar envío periódico del catálogo por correo
- Ingresar órdenes de compra
- Procesar pagos con tarjeta de crédito
- Presentar quejas
- Cancelar órdenes
- Consultar órdenes confirmadas (para agentes de depósito)
- Armar y empaquetar pedidos
- Seleccionar empresa de transporte
- Delegar entrega de pedidos
- Interactuar con inventario (disponibilidad y actualización de stock)
- Remitir quejas al gerente de relaciones

## Estructura de Clases
- **Persona** (clase base abstracta)
  - Cliente
  - AgenteDeposito
  - GerenteRelaciones
- **Producto**
- **Catalogo**
- **Inventario**
- **OrdenCompra** y **ItemOrden**
- **MetodoPago** (abstracta) y **TarjetaCredito**
- **Queja**
- **Pedido**, **Empaque**, **EmpresaTransporte**
- **ServicioTeleVentas** (coordinador principal)

## Conceptos de POO Aplicados
- **Herencia**: Persona como base para Cliente, AgenteDeposito, GerenteRelaciones
- **Polimorfismo**: Método `obtener_rol()` en subclases de Persona
- **Encapsulamiento**: Propiedades privadas con getters/setters
- **Abstracción**: Clases abstractas Persona y MetodoPago
- **Composición**: Catalogo contiene Productos, OrdenCompra contiene ItemOrden
- **Alta cohesión**: Cada clase tiene responsabilidades bien definidas
- **Bajo acoplamiento**: ServicioTeleVentas coordina sin dependencias directas

## Cómo Ejecutar
```bash
python main.py
```

## Ejemplo de Salida
```
=== Sistema TeleVentas ===

1. Consultando catálogo:
  - Laptop - $1200.0
  - Mouse - $25.0

2. Consultando producto P001:
  Laptop: Laptop de 15 pulgadas - $1200.0

3. Solicitando envío de catálogo:
Enviando catálogo por correo a juan@email.com

4. Ingresando orden de compra:
  Orden creada: ORD1, Total: $2425.0

5. Procesando pago:
Procesando pago de $2425.0 con tarjeta 3456
  Pago procesado exitosamente

...
```