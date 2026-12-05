def inicializar_inventario():
    """
    Crea y retorna la matriz inicial de inventario con al menos 5 artículos.
    Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo requerido]
    """
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 4, 10],
        ["ART-002", "Mouse Inalámbrico Óptico", 15, 12],
        ["ART-003", "Monitor LED 24 Pulgadas", 3, 8],
        ["ART-004", "Cable HDMI 2.0 (2m)", 20, 20],
        ["ART-005", "Memoria USB 64GB", 6, 15],
        ["ART-006", "Diadema con Micrófono", 9, 5]
    ]
    return inventario


def calcular_pedido(stock_actual, stock_minimo):
    """
    Función que determina la cantidad exacta a pedir para un artículo.
    - Si stock_actual < stock_minimo -> retorna (stock_minimo - stock_actual)
    - Si stock_actual >= stock_minimo -> retorna 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_inventario(inventario):
    """Procedimiento que imprime la matriz completa de inventario actual."""
    print("\n--- INVENTARIO ACTUAL EN BODEGA ---")
    print(f"{'CÓDIGO':<10} | {'ARTÍCULO':<28} | {'STOCK ACTUAL':<13} | {'STOCK MÍNIMO':<13}")
    print("-" * 72)
    for articulo in inventario:
        codigo, nombre, actual, minimo = articulo
        print(f"{codigo:<10} | {nombre:<28} | {actual:<13} | {minimo:<13}")


def procesar_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario, calcula la cantidad a pedir por artículo
    y muestra el reporte final de solicitudes.
    """
    print("\n--- REPORTE DE REABASTECIMIENTO ---")
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':<18} | {'ESTADO'}")
    print("-" * 72)

    total_unidades_pedir = 0

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        estado = "REABASTECER" if cantidad_pedir > 0 else "Stock suficiente"
        print(f"{nombre:<30} | {cantidad_pedir:<18} | {estado}")

    print("-" * 72)
    print(f"Total de unidades a solicitar al proveedor: {total_unidades_pedir}")


def agregar_articulo(inventario):
    """Permite agregar dinámicamente un nuevo artículo validando los datos."""
    print("\n--- AGREGAR NUEVO ARTÍCULO ---")
    codigo = input("Ingrese el código del artículo (ej. ART-007): ").strip().upper()
    nombre = input("Ingrese el nombre del artículo: ").strip()

    if not codigo or not nombre:
        print("Error: El código y el nombre no pueden estar vacíos.")
        return

    try:
        stock_actual = int(input("Ingrese el stock actual: "))
        stock_minimo = int(input("Ingrese el stock mínimo requerido: "))
        if stock_actual < 0 or stock_minimo < 0:
            print("Error: Los valores de stock no pueden ser negativos.")
            return
    except ValueError:
        print("Error: Debe ingresar números enteros válidos para el stock.")
        return

    inventario.append([codigo, nombre, stock_actual, stock_minimo])
    print(f"Artículo '{nombre}' agregado correctamente al inventario.")


def menu_principal():
    """Controla el flujo principal del programa."""
    matriz_inventario = inicializar_inventario()
    opcion = 0

    while opcion != 4:
        print("\n=============================================")
        print("   SISTEMA DE CONTROL DE INVENTARIO (POA)    ")
        print("=============================================")
        print("1. Ver inventario actual (Matriz)")
        print("2. Calcular reabastecimiento (Reporte de pedidos)")
        print("3. Agregar nuevo artículo al inventario")
        print("4. Salir")

        try:
            opcion = int(input("Seleccione una opción (1-4): "))
        except ValueError:
            print("Error: Ingrese un número válido entre 1 y 4.")
            continue

        if opcion == 1:
            mostrar_inventario(matriz_inventario)
        elif opcion == 2:
            procesar_reabastecimiento(matriz_inventario)
        elif opcion == 3:
            agregar_articulo(matriz_inventario)
        elif opcion == 4:
            print("Finalizando el sistema de inventario. ¡Hasta pronto!")
        else:
            print("Opción no reconocida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()