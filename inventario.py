# Problema 3 - Auditoría de Inventario
# Fundamentos de Programación - 213022

# Matriz: [Código, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["A001", "Teclado USB",        5,  10],
    ["A002", "Mouse Inalámbrico", 12,   8],
    ["A003", "Monitor 24\"",       2,   5],
    ["A004", "Cable HDMI",         0,   6],
    ["A005", "Auriculares",        7,   7],
    ["A006", "Webcam HD",          1,   4],
]

# -------------------------------------------------------------------
# MÓDULO: calcula cuántas unidades hay que pedir de un artículo
# -------------------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# -------------------------------------------------------------------
# SALIDA: informe de pedidos
# -------------------------------------------------------------------
def generar_informe(matriz):
    print("=" * 50)
    print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'Artículo':<22} {'Stock':>6} {'Mínimo':>7} {'A Pedir':>8}")
    print("-" * 50)

    for fila in matriz:
        codigo      = fila[0]
        nombre      = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

        estado = f"{cantidad_pedir} unidades" if cantidad_pedir > 0 else "Sin pedido"
        print(f"{nombre:<22} {stock_actual:>6} {stock_minimo:>7} {estado:>10}")

    print("=" * 50)

# Punto de entrada
generar_informe(inventario)