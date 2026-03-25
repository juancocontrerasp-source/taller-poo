"""
Programa principal para el Ejercicio 2: Sistema de Museo
"""

from servicios.sistema_museo import SistemaMuseo
from datos.datos_ejemplo import crear_datos_ejemplo
from datetime import datetime, timedelta


def main():
    # Inicializar sistema
    sistema = SistemaMuseo()

    # Cargar datos de ejemplo
    director, restaurador, encargado, visitante, museo_colab = crear_datos_ejemplo(sistema)

    print("=== Sistema de Museo ===")

    # Autenticar usuario
    print("\n1. Autenticando visitante:")
    try:
        usuario_autenticado = sistema.autenticar_usuario("visitante@email.com", "visit123")
        print(f"  Usuario autenticado: {usuario_autenticado.nombre} - {usuario_autenticado.obtener_rol()}")
    except ValueError as e:
        print(f"  Error: {e}")

    # Consultar catálogo
    print("\n2. Consultando catálogo de obras:")
    obras = sistema.consultar_obras()
    for obra in obras:
        print(f"  - {obra.titulo} ({obra.obtener_tipo()}) - {obra.autor} - Valoración: ${obra.valoracion}")

    # Consultar obras por sala
    print("\n3. Consultando obras por sala:")
    salas = sistema._catalogo.obtener_salas()  # Acceso directo para demo
    for sala in salas:
        print(f"  Sala: {sala.nombre}")
        obras_sala = sistema.consultar_obras_por_sala(sala)
        for obra in obras_sala:
            print(f"    - {obra.titulo}")

    # Consultar valoración total
    print(f"\n4. Valoración total del museo: ${sistema.consultar_valoracion_total()}")

    # Iniciar restauración
    print("\n5. Iniciando restauración:")
    obra_restaurar = obras[0]  # La Mona Lisa
    restauracion = sistema.iniciar_restauracion(obra_restaurar, "Limpieza y conservación")
    print(f"  Restauración iniciada para: {obra_restaurar.titulo}")

    # Finalizar restauración
    print("\n6. Finalizando restauración:")
    sistema.finalizar_restauracion(restauracion)
    print(f"  Restauración finalizada para: {obra_restaurar.titulo}")

    # Consultar historial de restauraciones
    print("\n7. Consultando historial de restauraciones:")
    historial = sistema.consultar_historial_restauraciones(obra_restaurar)
    for rest in historial:
        print(f"  - {rest.fecha_inicio.date()}: {rest.descripcion}")

    # Verificar restauraciones pendientes
    print("\n8. Verificando restauraciones pendientes:")
    pendientes = sistema.verificar_restauraciones_pendientes()
    if pendientes:
        for obra in pendientes:
            print(f"  - {obra.titulo} necesita restauración")
    else:
        print("  No hay restauraciones pendientes")

    # Solicitar cesión
    print("\n9. Solicitando cesión:")
    fecha_inicio = datetime.now() + timedelta(days=30)
    fecha_fin = fecha_inicio + timedelta(days=90)
    cesion = sistema.solicitar_cesion(obra_restaurar, museo_colab, 50000.0, fecha_inicio, fecha_fin)
    if cesion:
        print(f"  Cesión aprobada para: {obra_restaurar.titulo} al {museo_colab.nombre}")
    else:
        print(f"  Cesión en cola de espera para: {obra_restaurar.titulo}")

    # Consultar cesiones activas
    print("\n10. Consultando cesiones activas:")
    cesiones_activas = sistema.consultar_cesiones_activas()
    for ces in cesiones_activas:
        print(f"  - {ces.obra.titulo} cedida a {ces.museo_destino.nombre}")

    # Consultar obras disponibles para visitantes
    print("\n11. Consultando obras disponibles para visitantes:")
    obras_disponibles = sistema.consultar_obras_disponibles(visitante)
    for obra in obras_disponibles:
        print(f"  - {obra.titulo} ({obra.obtener_tipo()})")


if __name__ == "__main__":
    main()