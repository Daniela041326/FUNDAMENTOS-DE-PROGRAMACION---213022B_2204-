# Fase 5 - Evaluación Final POA | Problema 2
# Estudiante: Ruth Daniela Viuche Aldana

DESCUENTO = 0.15


def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


def formato_pesos(valor):
    # Separador de miles con punto, según el formato colombiano
    return f"{valor:,.0f}".replace(",", ".")


def mostrar_resultados(productos_seleccionados, categoria_objetivo, umbral):
    total_base = 0
    total_final = 0
    total_ahorro = 0

    print("\n" + "╔" + "═" * 76 + "╗")
    print("║" + "RESUMEN DE TU PEDIDO".center(76) + "║")
    print("╠" + "═" * 76 + "╣")
    print(f"║ {'PRODUCTO':<27} {'CATEGORÍA':<14} {'BASE':>15} {'FINAL':>15} ║")
    print("╟" + "─" * 76 + "╢")

    for producto in productos_seleccionados:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
        ahorro = precio_base - precio_final
        total_base += precio_base
        total_final += precio_final
        total_ahorro += ahorro

        print(f"║ {nombre[:27]:<27} {categoria[:14]:<14} "
              f"{formato_pesos(precio_base):>15} {formato_pesos(precio_final):>15} ║")
        if ahorro > 0:
            print("║" + f"  Descuento 15%: ahorro de {formato_pesos(ahorro)} COP".ljust(76) + "║")

    print("╟" + "─" * 76 + "╢")
    print(f"║ {'SUBTOTAL BASE':<54} {formato_pesos(total_base):>15} COP ║")
    print(f"║ {'DESCUENTO TOTAL':<54} {formato_pesos(total_ahorro):>15} COP ║")
    print(f"║ {'TOTAL A PAGAR':<54} {formato_pesos(total_final):>15} COP ║")
    print("╚" + "═" * 76 + "╝")


def mostrar_menu(menu, categoria_objetivo, umbral):
    print("\n" + "╔" + "═" * 72 + "╗")
    print("║" + "MENÚ DEL RESTAURANTE".center(72) + "║")
    print("╠" + "═" * 72 + "╣")
    print(f"║ {'N.º':<5} {'PRODUCTO':<30} {'CATEGORÍA':<15} {'PRECIO':>17} ║")
    print("╟" + "─" * 72 + "╢")
    for i, producto in enumerate(menu, start=1):
        nombre, categoria, precio = producto
        print(f"║ {i:<5} {nombre:<30} {categoria:<15} {formato_pesos(precio):>17} ║")
    print("╟" + "─" * 72 + "╢")
    promo = f" PROMOCIÓN: 15% en '{categoria_objetivo}' con precio superior a ${formato_pesos(umbral)} COP."
    print("║" + promo.ljust(72) + "║")
    print("║" + " Escribe los números separados por comas (ej: 1, 3, 7) o 0 para salir.".ljust(72) + "║")
    print("╚" + "═" * 72 + "╝")


def main():
    menu = [
        ["Hamburguesa clásica", "Platos", 28000],
        ["Pizza personal", "Platos", 32000],
        ["Limonada natural", "Bebidas", 9000],
        ["Café latte", "Bebidas", 12000],
        ["Brownie", "Postres", 15000],
        ["Cheesecake", "Postres", 22000],
        ["Ensalada especial", "Platos", 26000],
    ]
    categoria_objetivo = "Platos"
    umbral = 27000

    while True:
        mostrar_menu(menu, categoria_objetivo, umbral)

        seleccion = input("Selección: ").strip()

        try:
            numeros = [int(valor.strip()) for valor in seleccion.split(",")]
        except ValueError:
            print("Entrada inválida. Ejemplo válido: 1, 3, 7")
            continue
        if numeros == [0]:
            print("¡Gracias por tu visita!")
            break
        if 0 in numeros:
            print("No combines 0 (salir) con otros productos.")
            continue
        if any(n < 1 or n > len(menu) for n in numeros):
            print("Uno o más números no corresponden al menú.")
            continue

        numeros = list(dict.fromkeys(numeros))
        seleccionados = [menu[n - 1] for n in numeros]
        mostrar_resultados(seleccionados, categoria_objetivo, umbral)
        input("\nPresiona Enter para regresar al menú...")


if __name__ == "__main__":
    main()
