# Manual de Programación Orientada a Objetos

## Objetivo
Este proyecto académico demuestra la aplicación completa de los principios de Programación Orientada a Objetos (POO) mediante la implementación de dos sistemas reales: TeleVentas y Museo. El objetivo es evidenciar claramente conceptos como clasificación, generalización, especialización, jerarquía de clases, polimorfismo, encapsulamiento, abstracción, alta cohesión, bajo acoplamiento y principios SOLID.

## Estructura del Proyecto
```
taller-poo/
├── ejercicio1_televventas/
│   ├── main.py                 # Punto de entrada del sistema TeleVentas
│   ├── modelos/                # Clases de dominio
│   │   ├── __init__.py
│   │   ├── persona.py         # Persona, Cliente, AgenteDeposito, GerenteRelaciones
│   │   ├── producto.py        # Producto
│   │   ├── catalogo.py        # Catalogo
│   │   ├── inventario.py      # Inventario
│   │   ├── orden_compra.py    # OrdenCompra, ItemOrden
│   │   ├── metodo_pago.py     # MetodoPago, TarjetaCredito
│   │   ├── queja.py           # Queja
│   │   └── pedido.py          # Pedido, Empaque, EmpresaTransporte
│   ├── servicios/             # Lógica de negocio
│   │   ├── __init__.py
│   │   └── servicio_televventas.py  # Coordinador principal
│   ├── datos/                 # Datos de ejemplo
│   │   ├── __init__.py
│   │   └── datos_ejemplo.py
│   └── README.md              # Documentación específica del ejercicio
├── ejercicio2_museo/
│   ├── main.py
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── obra_arte.py       # ObraArte, Cuadro, Escultura, OtroObjeto
│   │   ├── restauracion.py    # Restauracion
│   │   ├── cesion.py          # Cesion, MuseoColaborador
│   │   ├── usuario.py         # Usuario, Director, RestauradorJefe, EncargadoCatalogo, Visitante
│   │   └── catalogo_museo.py  # CatalogoMuseo, Sala
│   ├── servicios/
│   │   ├── __init__.py
│   │   ├── servicio_autenticacion.py
│   │   └── sistema_museo.py   # Coordinador principal
│   ├── datos/
│   │   ├── __init__.py
│   │   └── datos_ejemplo.py
│   └── README.md
├── docs/
│   ├── manual_programacion.md  # Este archivo
│   ├── manual_pruebas.md      # Casos de prueba
│   ├── uml_ejercicio1.md      # Diagrama UML TeleVentas
│   └── uml_ejercicio2.md      # Diagrama UML Museo
├── tests/
│   ├── test_televventas.py    # Pruebas unitarias TeleVentas
│   └── test_museo.py          # Pruebas unitarias Museo
├── README.md                  # Documentación general del proyecto
└── .gitignore                 # Archivos a ignorar en Git
```

## Explicación de Clases

### Ejercicio 1: TeleVentas

#### Jerarquía de Clases
- **Persona** (abstracta): Clase base con atributos comunes (nombre, email, telefono)
  - **Cliente**: Especialización con dirección
  - **AgenteDeposito**: Especialización con ID de agente
  - **GerenteRelaciones**: Especialización con departamento

#### Clases de Dominio
- **Producto**: Representa items vendibles con encapsulamiento de stock
- **Catalogo**: Gestiona colección de productos (composición)
- **Inventario**: Controla stock disponible (bajo acoplamiento)
- **OrdenCompra** y **ItemOrden**: Representan pedidos con composición
- **MetodoPago** (abstracta): Interfaz para pagos
  - **TarjetaCredito**: Implementación concreta
- **Queja**: Registra problemas de clientes
- **Pedido**, **Empaque**, **EmpresaTransporte**: Gestión logística

#### Servicio Coordinador
- **ServicioTeleVentas**: Aplica patrón Fachada para coordinar todas las operaciones

### Ejercicio 2: Museo

#### Jerarquía de Clases
- **ObraArte** (abstracta): Base para todas las obras
  - **Cuadro**: Con atributo específico "tecnica"
  - **Escultura**: Con atributo específico "material"
  - **OtroObjeto**: Con atributo específico "descripcion"

- **Usuario** (abstracta): Base para roles del sistema
  - **Director**: Rol administrativo
  - **RestauradorJefe**: Gestiona restauraciones
  - **EncargadoCatalogo**: Maneja catálogo
  - **Visitante**: Acceso limitado

#### Clases de Dominio
- **Restauracion**: Registra procesos de conservación
- **Cesion** y **MuseoColaborador**: Gestionan préstamos
- **CatalogoMuseo** y **Sala**: Organizan obras por espacios
- **ServicioAutenticacion**: Controla acceso de usuarios

#### Servicio Coordinador
- **SistemaMuseo**: Coordina todas las funcionalidades del museo

## Conceptos de POO Aplicados

### 1. Abstracción
- Clases abstractas definen interfaces comunes sin implementación específica
- Ejemplos: `Persona`, `ObraArte`, `Usuario`, `MetodoPago`

### 2. Encapsulamiento
- Atributos privados con getters/setters apropiados
- Protección de estado interno de objetos
- Ejemplo: `_stock` en `Producto` con validación

### 3. Herencia
- Jerarquías claras de especialización
- Reutilización de código base
- Ejemplos: Herencia de `Persona` y `ObraArte`

### 4. Polimorfismo
- Métodos abstractos implementados diferente en subclases
- Ejemplos: `obtener_rol()`, `obtener_tipo()`, `procesar_pago()`

### 5. Composición
- Objetos contienen otros objetos como atributos
- Relaciones "tiene-un"
- Ejemplos: `Catalogo` contiene `Producto`s, `Sala` contiene `ObraArte`s

### 6. Alta Cohesión
- Cada clase tiene responsabilidad única y bien definida
- Métodos relacionados agrupados en misma clase

### 7. Bajo Acoplamiento
- Dependencias mínimas entre clases
- Servicios coordinadores manejan interacciones

### 8. Principios SOLID
- **S**: Single Responsibility - Cada clase una responsabilidad
- **O**: Open/Closed - Extensible sin modificar código existente
- **L**: Liskov Substitution - Subclases reemplazan a padres
- **I**: Interface Segregation - Interfaces específicas
- **D**: Dependency Inversion - Dependencias de abstracciones

## Cómo Ejecutar

### Requisitos
- Python 3.8+
- No requiere dependencias externas

### Ejecución
```bash
# Ejercicio 1: TeleVentas
cd ejercicio1_televventas
python main.py

# Ejercicio 2: Museo
cd ejercicio2_museo
python main.py
```

### Pruebas
```bash
# Ejecutar todas las pruebas
python -m pytest tests/

# Pruebas específicas
python -m pytest tests/test_televventas.py
python -m pytest tests/test_museo.py
```

## Arquitectura del Sistema
- **Separación por capas**: modelos (datos), servicios (lógica), datos (ejemplos)
- **Patrón Fachada**: Servicios principales coordinan subsistemas
- **Inyección de dependencias**: Servicios reciben componentes necesarios
- **Principio de responsabilidad única**: Cada módulo una función clara