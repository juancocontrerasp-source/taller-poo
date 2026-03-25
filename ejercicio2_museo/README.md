# Ejercicio 2: Sistema de Museo

## Descripción
Este ejercicio implementa un sistema de museo orientado a objetos que permite gestionar obras de arte, restauraciones, cesiones y consultas de visitantes.

## Funcionalidades
- Mantener catálogo de obras de arte (cuadros, esculturas, otros objetos)
- Registrar información detallada de obras (autor, periodo, valoración, fechas)
- Gestionar restauraciones automáticas cada 5 años o por daño inmediato
- Registrar fechas de inicio y fin de restauraciones
- Consultar historial de restauraciones ordenado por antigüedad
- Gestionar cesiones a otros museos con cola de espera
- Registrar importes y periodos de cesión
- Consultar valoración total de las obras
- Controlar autenticación de usuarios
- Permitir consultas de obras por sala para visitantes

## Estructura de Clases
- **ObraArte** (abstracta)
  - Cuadro (con técnica)
  - Escultura (con material)
  - OtroObjeto (con descripción)
- **Restauracion**
- **Cesion** y **MuseoColaborador**
- **CatalogoMuseo** y **Sala**
- **Usuario** (abstracta)
  - Director
  - RestauradorJefe
  - EncargadoCatalogo
  - Visitante
- **ServicioAutenticacion**
- **SistemaMuseo** (coordinador principal)

## Conceptos de POO Aplicados
- **Herencia**: ObraArte como base para Cuadro, Escultura, OtroObjeto; Usuario para roles específicos
- **Polimorfismo**: Método `obtener_tipo()` en subclases de ObraArte; `obtener_rol()` en subclases de Usuario
- **Encapsulamiento**: Propiedades privadas con getters
- **Abstracción**: Clases abstractas ObraArte y Usuario
- **Composición**: CatalogoMuseo contiene Obras y Salas; Sala contiene Obras
- **Alta cohesión**: Cada clase tiene responsabilidades específicas
- **Bajo acoplamiento**: SistemaMuseo coordina componentes sin dependencias directas

## Cómo Ejecutar
```bash
python main.py
```

## Ejemplo de Salida
```
=== Sistema de Museo ===

1. Autenticando visitante:
  Usuario autenticado: Juan Pérez - Visitante

2. Consultando catálogo de obras:
  - La Mona Lisa (Cuadro) - Leonardo da Vinci - Valoración: $1000000.0
  - David (Escultura) - Miguel Ángel - Valoración: $500000.0
  - Reloj de bolsillo (Otro Objeto) - Desconocido - Valoración: $1000.0

3. Consultando obras por sala:
  Sala: Sala Renacimiento
    - La Mona Lisa
    - David
  Sala: Sala Objetos
    - Reloj de bolsillo

4. Valoración total del museo: $1501000.0

...
```