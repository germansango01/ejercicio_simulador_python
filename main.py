"""
🏨  Simulador de comercio online

🎯 Objetivo
Gestionar productos, carrito de compras y generar resumen final.

Procesos principales:

Menú principal:
1 - Listar productos.
2 - Añadir al carrito.
3 - Eliminar del carrito.
4 - Finalizar compra.
5 - Salir.

Listar productos:
* Mostrar productos y stock.

Añadir al carrito:
* Seleccionar producto por ID.
* validar stock.
* actualizar carrito.

Eliminar del carrito:
* Quitar producto
* Actualizar stock temporal.

Finalizar compra:
* Calcular total
* Aplicar descuentos
* Guardar historial
* Actualizar stock.
"""
import sys
import os

# Agrega la ruta absoluta de la carpeta actual al path de búsqueda.
# Esto asegura que Python encuentre los módulos en la misma carpeta.
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from utils import show_menu, get_option, show_products_list, add_product_to_cart, remove_product_from_cart, checkout


def main() -> None:
    """
    Controlar el flujo principal del programa.
    """
    os.system('cls' if os.name == 'nt' else 'clear')

    while True:
        show_menu()
        opcion = get_option('Elije una opción: ', 1, 5)

        match opcion:
            case 1:
                show_products_list()
            case 2:
                add_product_to_cart()
            case 3:
                remove_product_from_cart()
            case 4:
                checkout()
            case 5:
                print("\n✅ Carrito de compras . ¡Hasta pronto!")
                break
            case _:
                print("❌ Opción no válida. Elige un número del 1 al 5.")

        if opcion in {1, 2, 3, 4}:
            input('\nPulsa Enter para continuar...')
            os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    main()
