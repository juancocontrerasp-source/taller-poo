# Taller de Programación Orientada a Objetos

## Descripción del Proyecto

Este proyecto académico implementa dos sistemas completos en Python que demuestran la aplicación práctica de los principios de Programación Orientada a Objetos (POO). Los sistemas desarrollados son:

1. **Sistema TeleVentas**: Gestión completa de ventas por teléfono con catálogo, órdenes, pagos, quejas y logística.
2. **Sistema de Museo**: Administración de obras de arte, restauraciones, cesiones y control de visitantes.

## Objetivos Académicos

- Demostrar dominio de conceptos fundamentales de POO: encapsulamiento, herencia, polimorfismo, abstracción
- Aplicar jerarquías de clases apropiadas con especialización y generalización
- Implementar composición y agregación para relaciones "tiene-un"
- Desarrollar alta cohesión y bajo acoplamiento entre módulos
- Aplicar principios SOLID en el diseño de software
- Crear sistemas funcionales y extensibles

## Estructura del Proyecto

```
taller-poo/
├── ejercicio1_televventas/     # Sistema TeleVentas
│   ├── main.py                # Punto de entrada
│   ├── modelos/               # Clases de dominio
│   ├── servicios/             # Lógica de negocio
│   ├── datos/                 # Datos de ejemplo
│   └── README.md              # Documentación específica
├── ejercicio2_museo/          # Sistema de Museo
│   ├── main.py
│   ├── modelos/
│   ├── servicios/
│   ├── datos/
│   └── README.md
├── docs/                      # Documentación completa
│   ├── manual_programacion.md # Conceptos POO aplicados
│   ├── manual_pruebas.md      # Casos de prueba
│   ├── uml_ejercicio1.md      # Diagrama UML TeleVentas
│   └── uml_ejercicio2.md      # Diagrama UML Museo
├── tests/                     # Pruebas unitarias
│   ├── test_televventas.py
│   └── test_museo.py
├── README.md                  # Este archivo
└── .gitignore                 # Archivos ignorados
```

## Requisitos del Sistema

- **Python**: 3.8 o superior
- **Dependencias**: Ninguna (solo bibliotecas estándar)
- **SO**: Compatible con Windows, Linux y macOS

## Instalación y Ejecución

### Clonar el Repositorio
```bash
git clone https://github.com/juanconcontrerasp-source/taller-poo.git
cd taller-poo
```

### Ejecutar Ejercicio 1: TeleVentas
```bash
cd ejercicio1_televventas
python main.py
```

### Ejecutar Ejercicio 2: Museo
```bash
cd ejercicio2_museo
python main.py
```

### Ejecutar Pruebas
```bash
# Todas las pruebas
python -m pytest tests/

# Pruebas específicas
python -m pytest tests/test_televventas.py
python -m pytest tests/test_museo.py
```

## Conceptos de POO Demostrados

### 1. Abstracción
- Clases abstractas que definen interfaces comunes
- Métodos abstractos implementados en subclases concretas

### 2. Encapsulamiento
- Atributos privados con acceso controlado
- Properties para validación y protección de estado

### 3. Herencia
- Jerarquías de especialización (Persona → Cliente/Empleado)
- Reutilización de código y comportamiento base

### 4. Polimorfismo
- Métodos con mismo nombre, comportamientos diferentes
- Interfaces comunes con implementaciones específicas

### 5. Composición
- Objetos que contienen otros objetos
- Relaciones "tiene-un" entre clases

### 6. Principios SOLID
- **S**: Responsabilidad única por clase
- **O**: Abierto a extensión, cerrado a modificación
- **L**: Sustitución de Liskov
- **I**: Segregación de interfaces
- **D**: Inversión de dependencias

## Funcionalidades Implementadas

### Sistema TeleVentas
- ✅ Gestión de catálogo de productos
- ✅ Sistema de órdenes de compra
- ✅ Procesamiento de pagos con tarjeta
- ✅ Gestión de quejas y reclamos
- ✅ Control de inventario
- ✅ Logística de pedidos y envíos
- ✅ Roles de usuario (Cliente, Agente, Gerente)

### Sistema de Museo
- ✅ Catálogo de obras de arte
- ✅ Gestión de restauraciones automáticas
- ✅ Sistema de cesiones con cola de espera
- ✅ Control de autenticación de usuarios
- ✅ Consultas por sala para visitantes
- ✅ Historial de restauraciones
- ✅ Roles especializados (Director, Restaurador, etc.)

## Arquitectura

### Patrón de Diseño
- **Separación por capas**: modelos, servicios, datos
- **Patrón Fachada**: Servicios coordinan operaciones complejas
- **Inyección de dependencias**: Componentes reciben dependencias necesarias

### Calidad del Código
- **PEP 8**: Convenciones de estilo Python
- **Documentación**: Docstrings en todas las clases y métodos
- **Nombres descriptivos**: Variables y métodos autoexplicativos
- **Modularidad**: Código organizado en módulos lógicos

## Pruebas

### Cobertura
- Pruebas unitarias para clases individuales
- Pruebas de integración para flujos completos
- Casos positivos y negativos
- Validación de excepciones

### Ejecución Automática
```bash
# Con reporte de cobertura
pip install pytest-cov
python -m pytest tests/ --cov=ejercicio1_televventas --cov=ejercicio2_museo --cov-report=html
```

## Documentación

### Manuales Disponibles
- `docs/manual_programacion.md`: Explicación detallada de conceptos POO aplicados
- `docs/manual_pruebas.md`: Casos de prueba y procedimientos de validación
- `docs/uml_ejercicio1.md`: Diagrama UML del sistema TeleVentas
- `docs/uml_ejercicio2.md`: Diagrama UML del sistema Museo

### Diagramas UML
Los diagramas muestran:
- Jerarquías de herencia
- Relaciones de composición
- Interfaces y abstracciones
- Flujos de operación principales

## Contribución

### Ramas Recomendadas
```
main                    # Rama principal estable
├── develop            # Rama de desarrollo
│   ├── feature/ejercicio1-televventas
│   └── feature/ejercicio2-museo
└── docs/documentacion
```

### Flujo de Trabajo
1. Crear rama feature desde `develop`
2. Desarrollar funcionalidad
3. Ejecutar pruebas
4. Merge a `develop`
5. Release desde `develop` a `main`

## Autor

**Juan Concon** - Desarrollo académico para taller de Programación Orientada a Objetos

## Licencia

Este proyecto es de uso académico exclusivamente.

---

*Proyecto desarrollado como demostración completa de principios de Programación Orientada a Objetos en Python.*