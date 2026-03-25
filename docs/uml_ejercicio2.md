# Diagrama UML - Ejercicio 2: Sistema de Museo

## Descripción General
El sistema de Museo implementa una arquitectura orientada a objetos compleja con múltiples jerarquías de herencia, composición para organizar obras en salas, y servicios especializados para gestión de restauraciones y cesiones. Utiliza polimorfismo para diferentes tipos de obras y roles de usuario.

## Diagrama de Clases

```
+----------------+       +-----------------+
|   ObraArte     |       |   Restauracion  |
|----------------|       |-----------------|
| - _titulo      |       | - _obra         |
| - _autor       |       | - _fecha_inicio |
| - _periodo     |       | - _fecha_fin    |
| - _valoracion  |       | - _descripcion  |
| - _fecha_creac |       | + obra          |
| - _fecha_entrada|      | + fecha_inicio  |
| - _en_restaurac|      | + fecha_fin      |
| - _fecha_ult_rest|     | + descripcion   |
| + titulo       |       | + finalizar()   |
| + autor        |       +-----------------+
| + periodo      |
| + valoracion   |
| + fecha_creacion|
| + fecha_entrada|
| + en_restauracion|
| + fecha_ultima_rest|
| + iniciar_rest()|
| + finalizar_rest()|
| + necesita_rest()|
| + obtener_tipo()|
+----------------+
          ^
          |
    +-----+-----+
    |           |
+---+---+  +----+----+  +-------------+
|Cuadro |  |Escultura|  | OtroObjeto  |
+-------+  +---------+  +-------------+
| - _tecnica    |  | - _material  |  | - _descripcion|
| + tecnica     |  | + material   |  | + descripcion |
+---------------+  +-------------+  +---------------+

+----------------+       +-----------------+
|    Usuario     |       | ServicioAutent  |
|----------------|       |-----------------|
| - _nombre      |       | - _usuarios     |
| - _email       |       | + registrar()   |
| - _contrasena  |       | + autenticar()  |
| + nombre       |       +-----------------+
| + email        |
| + contrasena   |
| + obtener_rol()|
+----------------+
          ^
          |
    +-----+-----+-----+
    |     |     |     |
+---+---+ +-+---+ +---+---+
|Director| |RestJ| |EncCat|  +--------+
+--------+ +-----+ +-------+  |Visitante|
                              +---------+

+----------------+       +-----------------+
|   CatalogoMuseo|       |      Sala       |
|----------------|       |-----------------|
| - _obras       |       | - _nombre       |
| - _salas       |       | - _descripcion  |
| + agregar_obra()|      | - _obras        |
| + consultar_obras|     | + nombre        |
| + consultar_por_sala|  | + descripcion   |
| + consultar_val_total| | + obras         |
| + agregar_sala()|     | + agregar_obra() |
| + obtener_salas()|    | + remover_obra() |
+----------------+       +-----------------+

+----------------+       +-----------------+
|     Cesion     |       |MuseoColaborador|
|----------------|       |-----------------|
| - _obra        |       | - _nombre       |
| - _museo_dest  |       | - _pais         |
| - _importe     |       | + nombre        |
| - _fecha_inicio|       | + pais          |
| - _fecha_fin   |       +-----------------+
| - _activa      |
| + obra         |
| + museo_destino|
| + importe      |
| + fecha_inicio |
| + fecha_fin    |
| + activa       |
| + finalizar()  |
+----------------+

+----------------+       +-----------------+
|  SistemaMuseo  |       |                 |
|----------------|       |                 |
| - _catalogo    |       |                 |
| - _autenticacion|      |                 |
| - _restauraciones|     |                 |
| - _cesiones    |       |                 |
| - _cola_espera |       |                 |
| + registrar_usuario|   |                 |
| + autenticar_usuario|  |                 |
| + agregar_obra_cat|    |                 |
| + consultar_obras|     |                 |
| + agregar_sala()|      |                 |
| + consultar_por_sala|  |                 |
| + consultar_val_total| |                 |
| + iniciar_restaurac|   |                 |
| + finalizar_restaurac| |                 |
| + consultar_hist_rest| |                 |
| + verificar_rest_pend| |                 |
| + solicitar_cesion|    |                 |
| + finalizar_cesion|    |                 |
| + consultar_ces_act|   |                 |
| + consultar_obras_disp| |                 |
+----------------+       +-----------------+
```

## Relaciones

### Herencia
- `Cuadro`, `Escultura`, `OtroObjeto` heredan de `ObraArte`
- `Director`, `RestauradorJefe`, `EncargadoCatalogo`, `Visitante` heredan de `Usuario`

### Composición
- `CatalogoMuseo` contiene colección de `ObraArte` y `Sala`
- `Sala` contiene colección de `ObraArte`
- `SistemaMuseo` contiene `CatalogoMuseo`, `ServicioAutenticacion`, etc.

### Asociación
- `Restauracion` se asocia con `ObraArte`
- `Cesion` se asocia con `ObraArte` y `MuseoColaborador`

### Agregación
- `SistemaMuseo` agrega colecciones de `Restauracion` y `Cesion`

## Atributos y Métodos

### Clases Abstractas
- `ObraArte`: Define interfaz común con método abstracto `obtener_tipo()`
- `Usuario`: Define interfaz común con método abstracto `obtener_rol()`

### Encapsulamiento
- Atributos privados con properties públicas
- Estado interno protegido de modificaciones externas
- Validación de estados (ej: fechas de restauración)

### Polimorfismo
- `obtener_tipo()`: Devuelve tipo específico en cada subclase de `ObraArte`
- `obtener_rol()`: Devuelve rol específico en cada subclase de `Usuario`

## Flujo de Operaciones

1. **Autenticación**: `Usuario` → `SistemaMuseo.autenticar_usuario()` → `ServicioAutenticacion`
2. **Gestión de Catálogo**: `ObraArte` → `SistemaMuseo.agregar_obra_catalogo()` → `CatalogoMuseo`
3. **Restauraciones**: `ObraArte` → `SistemaMuseo.iniciar_restauracion()` → `Restauracion`
4. **Cesiones**: `ObraArte` + `MuseoColaborador` → `SistemaMuseo.solicitar_cesion()` → `Cesion`

## Gestión de Restauraciones

```
ObraArte.necesita_restauracion()
    ↓
SistemaMuseo.verificar_restauraciones_pendientes()
    ↓
SistemaMuseo.iniciar_restauracion()
    ↓
Restauracion (estado: iniciada)
    ↓
SistemaMuseo.finalizar_restauracion()
    ↓
ObraArte.fecha_ultima_restauracion actualizada
```

## Sistema de Cesiones con Cola de Espera

```
Solicitar Cesion
    ↓
¿Obra disponible?
    ├── Sí → Crear Cesion
    └── No → Agregar a cola_espera
         ↓
Finalizar Cesion
    ↓
¿Hay elementos en cola?
    ├── Sí → Procesar siguiente
    └── No → Fin
```

## Principios SOLID Aplicados

- **S**: Cada clase tiene responsabilidad única (ej: `ServicioAutenticacion` solo autenticación)
- **O**: Sistema extensible mediante nuevas subclases de `ObraArte` o `Usuario`
- **L**: Subclases pueden reemplazar a clases base sin alterar comportamiento
- **I**: Interfaces abstractas minimalistas
- **D**: `SistemaMuseo` depende de abstracciones, no implementaciones concretas