# Diagrama UML - Ejercicio 1: Sistema TeleVentas

## Descripción General
El sistema TeleVentas está diseñado con una arquitectura orientada a objetos que sigue los principios SOLID y promueve el bajo acoplamiento y alta cohesión. Utiliza herencia para crear jerarquías de clases, composición para relaciones "tiene-un", y polimorfismo para comportamientos específicos.

## Diagrama de Clases

```
+----------------+       +-----------------+
|    Persona     |       |    Producto     |
|----------------|       |-----------------|
| - _nombre      |       | - _id_producto  |
| - _email       |       | - _nombre       |
| - _telefono    |       | - _descripcion  |
| + nombre       |       | - _precio       |
| + email        |       | - _stock        |
| + telefono     |       | + id_producto   |
+----------------+       | + nombre        |
| + obtener_rol()|       | + descripcion   |
+----------------+       | + precio        |
          ^              | + stock         |
          |              +-----------------+
          |
    +-----+-----+
    |           |
+---+---+  +----+----+  +-------------+
|Cliente|  |AgenteDep|  |GerenteRelac|
+-------+  +---------+  +-------------+
| - _direccion     |  | - _id_agente  |  | - _departamento|
| + direccion      |  | + id_agente   |  | + departamento |
+------------------+  +--------------+  +---------------+

+----------------+       +-----------------+
|   Catalogo     |       |   Inventario    |
|----------------|       |-----------------|
| - _productos   |<------| - _stock        |
| + agregar_prod()|      | + actualizar()  |
| + consultar()   |      | + consultar()   |
| + consultar_prod|      | + reducir()     |
+----------------+       +-----------------+

+----------------+       +-----------------+
| MetodoPago     |       |     Queja       |
|----------------|       |-----------------|
| - _titular     |       | - _cliente      |
| + titular      |       | - _descripcion  |
| + procesar_pago|       | - _fecha        |
+----------------+       | - _resuelta     |
          ^              | + cliente       |
          |              | + descripcion   |
          |              | + fecha         |
    +-----+-----+        | + resuelta      |
    | TarjetaCred|       | + resolver()    |
    +------------+       +-----------------+
    | - _numero   |
    | - _fecha_venc|
    | - _cvv      |
    | + numero    |
    | + fecha_venc|
    | + cvv       |
    +------------+

+----------------+       +-----------------+
|  OrdenCompra   |       |    ItemOrden    |
|----------------|       |-----------------|
| - _cliente     |       | - _producto     |
| - _id_orden    |       | - _cantidad     |
| - _items       |<>-----| + producto      |
| - _fecha       |       | + cantidad      |
| - _confirmada  |       | + subtotal()    |
| + cliente      |       +-----------------+
| + id_orden     |
| + items        |
| + fecha        |
| + confirmada   |
| + agregar_item()|
| + calcular_total|
| + confirmar()   |
| + cancelar()    |
+----------------+

+----------------+       +-----------------+
|    Pedido      |       |    Empaque      |
|----------------|       |-----------------|
| - _orden       |       | - _pedido       |
| - _fecha_creac |       | - _tipo_empaque |
| - _empacado    |       | + pedido        |
| - _enviado     |       | + tipo_empaque  |
| + orden        |       +-----------------+
| + fecha_creacion|
| + empacado     |
| + enviado      |
| + marcar_empacado|
| + marcar_enviado|
+----------------+

+----------------+       +-----------------+
|EmpresaTransport|       |ServicioTeleVent|
|----------------|       |-----------------|
| - _nombre      |       | - _catalogo     |
| - _costo_kg    |       | - _inventario   |
| + nombre       |       | - _ordenes      |
| + costo_por_kg |       | - _quejas       |
| + calcular_costo|      | - _pedidos      |
+----------------+       | - _empresas_tr |
|                 |       | + agregar_prod()|
|                 |       | + consultar_cat()|
|                 |       | + ingresar_orden|
|                 |       | + procesar_pago()|
|                 |       | + presentar_queja|
|                 |       | + cancelar_orden()|
|                 |       | + consultar_ord_conf|
|                 |       | + armar_pedido() |
|                 |       | + empaquetar_ped()|
|                 |       | + seleccionar_tr()|
|                 |       | + delegar_entrega()|
|                 |       | + consultar_disp()|
|                 |       | + actualizar_stock|
|                 |       | + remitir_quejas()|
+----------------+       +-----------------+
```

## Relaciones

### Herencia
- `Cliente`, `AgenteDeposito`, `GerenteRelaciones` heredan de `Persona`
- `TarjetaCredito` hereda de `MetodoPago`

### Composición
- `Catalogo` contiene colección de `Producto`
- `OrdenCompra` contiene colección de `ItemOrden`
- `ServicioTeleVentas` contiene instancias de `Catalogo`, `Inventario`, etc.

### Asociación
- `Pedido` se asocia con `OrdenCompra`
- `Empaque` se asocia con `Pedido`
- `Queja` se asocia con `Cliente`

### Dependencia
- `ServicioTeleVentas` depende de todas las clases de modelo para coordinar operaciones

## Atributos y Métodos

### Clases Abstractas
- `Persona`: Define interfaz común con método abstracto `obtener_rol()`
- `MetodoPago`: Define interfaz de pago con método abstracto `procesar_pago()`

### Encapsulamiento
- Todos los atributos son privados (prefijo `_`)
- Acceso controlado mediante properties
- Validación en setters (ej: stock no negativo)

### Polimorfismo
- `obtener_rol()`: Implementado diferente en cada subclase de `Persona`
- `procesar_pago()`: Implementado diferente en subclases de `MetodoPago`

## Flujo de Operaciones

1. **Consulta de Catálogo**: `ServicioTeleVentas` → `Catalogo.consultar_catalogo()`
2. **Orden de Compra**: `Cliente` → `ServicioTeleVentas.ingresar_orden()` → `OrdenCompra`
3. **Pago**: `OrdenCompra` + `TarjetaCredito` → `ServicioTeleVentas.procesar_pago()`
4. **Logística**: `OrdenCompra` → `Pedido` → `Empaque` → `EmpresaTransporte`

## Principios SOLID Aplicados

- **S**: Cada clase tiene responsabilidad única
- **O**: Sistema extensible mediante herencia y composición
- **L**: Subclases pueden reemplazar a clases base
- **I**: Interfaces específicas y minimalistas
- **D**: Dependencias de abstracciones, no concretas