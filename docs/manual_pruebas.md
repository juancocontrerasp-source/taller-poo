# Manual de Pruebas

## Casos de Prueba Funcionales

### Ejercicio 1: Sistema TeleVentas

#### Caso 1: Consultar Catálogo
**Objetivo**: Verificar que el catálogo muestre productos correctamente.

**Entradas**:
- Sistema con productos registrados

**Pasos**:
1. Inicializar ServicioTeleVentas
2. Cargar datos de ejemplo
3. Llamar a `consultar_catalogo()`

**Resultado esperado**:
```
- Laptop - $1200.0
- Mouse - $25.0
```

#### Caso 2: Procesar Orden de Compra
**Objetivo**: Verificar creación y procesamiento de órdenes.

**Entradas**:
- Cliente registrado
- Productos en catálogo
- Método de pago válido

**Pasos**:
1. Crear cliente
2. Crear orden con items
3. Procesar pago con tarjeta
4. Confirmar orden

**Resultado esperado**:
- Orden creada con ID único
- Total calculado correctamente
- Pago procesado exitosamente
- Orden marcada como confirmada

#### Caso 3: Gestionar Inventario
**Objetivo**: Verificar control de stock.

**Entradas**:
- Producto con stock inicial

**Pasos**:
1. Consultar disponibilidad
2. Reducir stock
3. Verificar stock actualizado

**Resultado esperado**:
- Stock inicial correcto
- Reducción aplicada
- Nuevo stock reflejado

#### Caso 4: Gestionar Quejas
**Objetivo**: Verificar registro y remisión de quejas.

**Entradas**:
- Cliente y gerente registrados

**Pasos**:
1. Cliente presenta queja
2. Gerente consulta quejas pendientes
3. Resolver queja

**Resultado esperado**:
- Queja registrada con fecha
- Queja visible para gerente
- Queja marcada como resuelta

#### Caso 5: Logística de Pedidos
**Objetivo**: Verificar armado, empaque y envío.

**Entradas**:
- Orden confirmada
- Empresa de transporte registrada

**Pasos**:
1. Armar pedido desde orden
2. Empaquetar pedido
3. Seleccionar transporte
4. Delegar entrega

**Resultado esperado**:
- Pedido creado y marcado como armado
- Empaque asignado
- Transporte seleccionado
- Pedido marcado como enviado

### Ejercicio 2: Sistema de Museo

#### Caso 1: Autenticación de Usuarios
**Objetivo**: Verificar control de acceso.

**Entradas**:
- Usuario registrado con email y contraseña

**Pasos**:
1. Intentar autenticar con credenciales correctas
2. Intentar autenticar con credenciales incorrectas

**Resultado esperado**:
- Autenticación exitosa con credenciales válidas
- Error con credenciales inválidas

#### Caso 2: Gestionar Catálogo de Obras
**Objetivo**: Verificar registro y consulta de obras.

**Entradas**:
- Obras de diferentes tipos

**Pasos**:
1. Agregar obras al catálogo
2. Consultar todas las obras
3. Consultar obras por sala

**Resultado esperado**:
- Obras registradas correctamente
- Lista completa de obras
- Obras filtradas por sala

#### Caso 3: Sistema de Restauraciones
**Objetivo**: Verificar gestión automática de restauraciones.

**Entradas**:
- Obra con fecha de última restauración antigua

**Pasos**:
1. Verificar obras que necesitan restauración
2. Iniciar restauración
3. Finalizar restauración
4. Consultar historial

**Resultado esperado**:
- Obra identificada como pendiente
- Restauración iniciada correctamente
- Restauración finalizada
- Historial actualizado y ordenado

#### Caso 4: Gestionar Cesiones
**Objetivo**: Verificar préstamos con cola de espera.

**Entradas**:
- Obra disponible
- Museo colaborador

**Pasos**:
1. Solicitar cesión de obra disponible
2. Solicitar cesión de obra ya cedida
3. Finalizar cesión activa
4. Verificar procesamiento de cola

**Resultado esperado**:
- Primera cesión aprobada
- Segunda solicitud en cola
- Cesión finalizada
- Siguiente solicitud procesada

#### Caso 5: Consultas de Visitantes
**Objetivo**: Verificar acceso limitado para visitantes.

**Entradas**:
- Usuario visitante autenticado
- Obras disponibles y cedidas

**Pasos**:
1. Consultar obras disponibles
2. Verificar que obras cedidas no aparecen

**Resultado esperado**:
- Solo obras no cedidas visibles
- Información completa de obras disponibles

## Ejecución de Pruebas

### Pruebas Unitarias
```bash
# Ejecutar pruebas de TeleVentas
python -m pytest tests/test_televventas.py -v

# Ejecutar pruebas de Museo
python -m pytest tests/test_museo.py -v

# Ejecutar todas las pruebas
python -m pytest tests/ -v
```

### Cobertura de Pruebas
```bash
# Instalar pytest-cov si no está disponible
pip install pytest-cov

# Ejecutar con cobertura
python -m pytest tests/ --cov=ejercicio1_televventas --cov=ejercicio2_museo --cov-report=html
```

## Ejemplos de Ejecución en Consola

### TeleVentas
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
```

### Museo
```
=== Sistema de Museo ===

1. Autenticando visitante:
  Usuario autenticado: Juan Pérez - Visitante

2. Consultando catálogo de obras:
  - La Mona Lisa (Cuadro) - Leonardo da Vinci - Valoración: $1000000.0
  - David (Escultura) - Miguel Ángel - Valoración: $500000.0

3. Consultando obras por sala:
  Sala: Sala Renacimiento
    - La Mona Lisa
    - David

4. Valoración total del museo: $1501000.0
```

## Validación de Resultados

### Criterios de Éxito
- ✅ Todas las pruebas pasan sin errores
- ✅ Salidas coinciden con resultados esperados
- ✅ No hay excepciones no manejadas
- ✅ Funcionalidades críticas operativas
- ✅ Datos persistentes correctamente entre operaciones

### Manejo de Errores
- Las pruebas deben validar tanto casos positivos como negativos
- Excepciones esperadas deben ser capturadas y verificadas
- Estados inválidos deben ser rechazados apropiadamente

### Métricas de Calidad
- Cobertura de código > 80%
- Tiempo de ejecución de pruebas < 30 segundos
- Zero fallos en pruebas críticas