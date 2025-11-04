"""
utils.py
---------
Funciones utilitarias para interacción con el usuario y presentación de información.
"""
from products import find_product
from cart import cart_items, get_products, add_to_cart, remove_from_cart, cart_checkout


def show_menu() -> None:
    """
    Muestra el menú principal con las opciones disponibles.
    """
    print("\n" + "=" * 50)
    print(f"{' ' * 15}MENÚ PRINCIPAL")
    print("=" * 50)
    print("1 - Listar productos.")
    print("2 - Añadir al carrito.")
    print("3 - Eliminar del carrito.")
    print("4 - Finalizar compra.")
    print("5 - Salir.")
    print("-" * 50)


def get_option(mensaje, minimo, maximo):
    """
    Solicita al usuario una opción numérica y valida que esté dentro de un rango.

    Args:
        mensaje (str): Texto mostrado al pedir la opción.
        minimo (int): Valor mínimo permitido.
        maximo (int): Valor máximo permitido.

    Return:
        int: Opción válida introducida por el usuario.
    """
    # Seleccionar opción.
    while True:
        try:
            valor = int(input(mensaje))
            if valor < minimo or valor > maximo:
                print(f"❌ Debes ingresar un número {minimo} - {maximo}.")
                continue
            return valor
        except ValueError:
            print("❌ Entrada inválida. Introduce un número válido.")
        except (EOFError, KeyboardInterrupt):
            print("\n ⚠️ Entrada interrumpida por el usuario.")
            raise


def show_products_list() -> None:
    """
    Muestra la lista de productos disponibles con stock > 0.
    """
    # Obtener los productos actuales.
    products = get_products()

    # Validar si no hay productos.
    if not products:
        print("-" * 50)
        print("\nNo hay productos disponibles en este momento.\n")
        print("-" * 50)
        return

    # Mostrar los productos disponibles.
    print("\n" + "=" * 50)
    print(f"{' ' * 10}Productos Disponibles")
    print("=" * 50)
    print(f"{'Id':<5} {'Producto':<25} {'Precio':<10} {'Stock':<10}")
    print("-" * 50)
    for product in products:
        if product['stock'] > 0:
            print(f"{product['id']:<5} {product['name']:<25} €{product['price']:<10.2f} {product['stock']:<10}")
    print("-" * 50)


def add_product_to_cart():
    """
    Interfaz para añadir productos al carrito.
    Solicita al usuario el ID y la cantidad, valida stock y actualiza el carrito.

    Return:
        bool: True si el producto se añadió con éxito, False si la acción falló o fue cancelada.
    """
    # Mostrar la lista de productos.
    show_products_list()

    # Obtener los productos actuales.
    products = get_products()

    # Validar si no hay productos
    if not products:
        return False

    # Seleccionar ID
    select_id = None
    while True:
        try:
            # Solicitar la entrada como texto.
            input_id = input("Ingresa el Id del producto a ingresar al carrito (o presiona Enter para cancelar): ").strip()

            # Cancelar acción.
            if not input_id:
                print("▶️ Acción cancelada por el usuario.")
                return False

            # Convertir a entero.
            select_id = int(input_id)

            # Buscar producto por ID.
            product = find_product(products, select_id)
    
            # Validar si existe.
            if not product:
                print(f"❌ El producto con Id {select_id} no está disponible. Intenta de nuevo.")
                continue
            break
        except ValueError:
            print("❌ Entrada no válida. Ingresa solo números para el ID del producto.")
        except (EOFError, KeyboardInterrupt):
            print("\n ⚠️ Entrada interrumpida por el usuario.")
            return False

    # Seleccionar Cantidad.
    amount = None
    while True:
        try:
            amount = int(input(f'Ingrese cantidad a comprar (disponibles: {product.get("stock", 0)}): ').strip())
            if amount < 1:
                print("❌ Debes ingresar una cantidad mínima de 1.")
                continue
            if amount > product.get("stock", 0):
                print(f"❌ Stock insuficiente. Cantidad disponible: {product.get('stock', 0)}")
                continue
            break
        except ValueError:
            print("❌ Entrada inválida. Introduce un número válido.")
        except (EOFError, KeyboardInterrupt):
            print("\n⚠️ Entrada interrumpida por el usuario.")
            return False

    # Agregar producto al carrito.
    add_cart = add_to_cart(product["id"], amount)

    # Validar si se agrego correctamente.
    if add_cart:
        print(f"\n✅ Añadido al carrito: {product['name']} x {amount}")
        return True
    else:
        print("\n❌ No se pudo añadir al carrito.")
        return False


def remove_product_from_cart():
    """
    Interfaz para eliminar productos del carrito.
    Muestra los items, solicita el ID y la cantidad a remover, y libera el stock.

    Return:
        bool: True si el producto fue eliminado o reducido, False si la acción falló o fue cancelada.
    """
    # Validar si hay items en carrito.
    if not cart_items:
        print("\nEl carrito está vacío.")
        return False

    # Mostrar los items del carrito.
    print("\nContenido del carrito:")
    print("-" * 50)
    print(f"{'Id':<5} {'Producto':<22} {'Precio':<10} {'Cantidad':<10}")
    print("-" * 50)
    for item in cart_items:
        print(f"{item['id']:<5} {item['name']:<22} €{item['price']:<10.2f} {item['quantity']:<10}")
    print("-" * 50)

    # Seleccionar ID Producto.
    product_id = None
    item_found = None
    while True:
        try:
            # Solicitar id.
            input_id = input("Ingresa el Id del producto a eliminar (o presiona Enter para cancelar): ").strip()

            # Cancelar acción.
            if not input_id:
                print("▶️ Acción cancelada por el usuario.")
                return False

            # Convertir a entero.
            product_id = int(input_id)

            # Validar si se encuentra item.
            for item in cart_items:
                if item["id"] == product_id:
                    item_found = item
                    break

            # Validar si existe.
            if not item_found:
                print(f"⚠️ El producto con ID {product_id} no se encuentra en el carrito. Intenta de nuevo.")
                continue
            break
        except ValueError:
            print("❌ Entrada inválida. Ingresa un número válido para el ID.")
        except (EOFError, KeyboardInterrupt):
            print("\n ⚠️ Entrada interrumpida por el usuario.")
            return False

    # Seleccionar Cantidad.
    qty_remove = None
    while True:
        try:
            qty_remove = int(input(f'Cantidad de {item_found["name"]} a eliminar (max {item_found['quantity']}): ').strip())
            if qty_remove < 1:
                print("❌ Debes ingresar una cantidad mínima de 1.")
                continue
            if qty_remove > item_found['quantity']:
                print(f"❌ Cantidad (max {item_found['quantity']})")
                continue
            break
        except ValueError:
            print("❌ Entrada inválida. Introduce un número válido.")
        except (EOFError, KeyboardInterrupt):
            print("\n ⚠️ Entrada interrumpida por el usuario.")
            return False

    # Eliminar del carrito.
    remove_cart = remove_from_cart(product_id, qty_remove)

    # Validar si se elimino correctamente.
    if remove_cart:
        print("✅ Carrito actualizado correctamente.")
        return True
    else:
        print("❌ No se pudo actualizar el carrito.")
        return False


def checkout():
    """
    Finaliza la compra:
    Llama al proceso de pago y muestra el resumen de la transacción o un mensaje de error al usuario.

    Return:
        bool: True si la compra se finalizó con éxito, False si hubo un error.
    """
    # Finalizar la compra.
    result = cart_checkout()

    # Validar si finalizó con exito la compra.
    if result.get("success"):
        # Extraer la información de la compra.
        subtotal = result.get("subtotal", 0)
        total_paid = result.get("total_paid", 0)
        discount_applied = result.get("discount_applied", False)
        discount = result.get("discount", 0)
        discount_percentage = int(discount * 100)
        discount_amount = result.get("discount_amount", 0)

        # Mostrar el resumen de la compra.
        print("\n" + "=" * 50)
        print(f"{' ' * 15}✅ COMPRA FINALIZADA")
        print("=" * 50)
        print(f"{'Producto':<18} | {'Qty':<5} | {'Precio':<10} | {'Monto':<8}")
        print("-" * 50)
        
        # Mostrar la lista de items comprados
        for item in result.get("items", []):
            amount = item['price'] * item['quantity']
            print(f"{item['name']:<18} | {item['quantity']:<5} | €{item['price']:<9.2f} | €{amount:<7.2f}")
        print("-" * 50)

        # Mostrar el subtotal de la compra.
        print(f"{'SUBTOTAL':<39} | €{subtotal:<9.2f}")

        # Mostrar el descuento si aplica.
        if discount_applied:
            print(f"{f'DESCUENTO ({discount_percentage}%)':<39} | -€{discount_amount:<8.2f}")

        # Mostrar total de la compra.
        print("-" * 50)
        print(f"{'TOTAL A PAGAR':<39} | €{total_paid:<9.2f}")
        print("\n" + result.get("message", ""))
        print("=" * 50)
        return True
    else:
        print("\n❌ ERROR AL FINALIZAR COMPRA")
        # Mostrar el mensaje de error de cart_checkout.
        print(result.get("message", "Error desconocido en el proceso de pago."))
        return False