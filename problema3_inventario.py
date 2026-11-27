# Fase 5 - Evaluación Final POA
# Problema 3: Cálculo de reabastecimiento de inventario

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta a pedir según el stock actual y mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def procesar_inventario(inventario):
    """Recorre la matriz de inventario y muestra cuánto pedir por artículo."""
    print("\n=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} ({codigo}) | Cantidad a pedir: {cantidad_pedir}")


def main():
    # Matriz: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado mecánico", 4, 10],
        ["ART-02", "Mouse inalámbrico", 15, 10],
        ["ART-03", "Cable HDMI 2.0", 2, 8],
        ["ART-04", "Memoria USB 64GB", 12, 12],
        ["ART-05", "Monitor 24 pulgadas", 1, 5],
        ["ART-06", "Base refrigerante", 7, 6],
    ]

    procesar_inventario(inventario)


if __name__ == "__main__":
    main()
