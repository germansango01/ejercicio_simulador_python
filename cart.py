"""
cart.py
---------
Funciones para el carrito de compras.
"""
from products import get_products, reduce_stock, increase_stock, save_products, find_product
from purchases import log_purchase, get_current_time

# Porcentaje de descuento.
DISCOUNT = 0.15
# Monto mínimo de compra para aplicar el descuento.
MIN_AMOUNT = 500.00
# Variable global carrito.
cart_items = []


def add_to_cart(product_id, qty):
    """
    Agregar cantidad de unidades del producto al carrito y actualiza el stock.

    Args:
        product_id (int): ID del producto a agregar.
        qty (int): Cantidad a agregar.

    Return:
        bool: True si el producto fue agregado o actualizado, False si hay error.
    """
    global cart_items

    # Validar mayor a cero.
    if qty <= 0:
        return False
    
    # Obtener productos.
    products = get_products()

    # Buscar producto.
    product = find_product(products, product_id)

    # Validar si existe producto.
    if not product:
        return False

    # Rebajar stock.
    if not reduce_stock(products, product_id, qty):
        return False

    # Actualizar stock si ya esta en carrito.
    for item in cart_items:
        if item["id"] == product_id:
            item["quantity"] += qty
            return True

    # Agregar al carrito si no existe.
    cart_items.append({
        "id": product["id"],
        "name": product["name"],
        "price": product["price"],
        "quantity": qty
    })
    return True


def remove_from_cart(product_id, qty):
    """
    Quitar cantidad de unidades del carrito y actualiza el stock.

    Args:
        product_id (int): ID del producto a eliminar.
        qty (int): Cantidad a eliminar.

    Return:
        bool: True si se modificó el carrito, False si el producto no estaba o qty <= 0.
    """
    global cart_items

    # Obtener productos.
    products = get_products()

    # Recorrer todos los item del carrito
    for i, item in enumerate(cart_items):
        # Validar si exite id del producto.
        if item["id"] == product_id:
            current_qty = item["quantity"]
            if qty >= current_qty:
                # eliminar todo el item
                increase_stock(products, product_id, current_qty)
                cart_items.pop(i)
            else:
                # actualizar solo cantidad
                increase_stock(products, product_id, qty)
                item["quantity"] = current_qty - qty
            return True
    return False


def cart_total():
    """
    Calcular el total del carrito.

    Return:
        float: El valor total de todos los artículos en el carrito.
    """
    return sum(item["price"] * item["quantity"] for item in cart_items)


def apply_discount(subtotal):
    """
    Calcular y aplicar el descuento si el subtotal supera el monto mínimo.

    Args:
        subtotal (float): El monto total de la compra antes del descuento.

    Return:
        float: El monto total final después de aplicar el descuento.
    """
    if subtotal >= MIN_AMOUNT:
        reduction = subtotal * DISCOUNT
        total_final = subtotal - reduction
        return round(total_final, 2)
    else:
        return subtotal


def cart_checkout():
    """
    Finalizar la compra:
    Calcula el total con descuento (si aplica), persiste el stock y registra la compra.

    Return:
        dict: Diccionario con el resultado de la compra.
    """
    global cart_items

    # Obtener productos.
    products = get_products()

    # Validacion de carrito con productos.
    if not cart_items:
        return {"success": False, "message": f"\nCarrito de compras vacio"}

    # validacion de productos existan.
    for item in cart_items:
        product = find_product(products, item["id"])
        if not product:
            return {"success": False, "message": f"Producto {item['id']} no existe."}
        if product.get("stock", 0) < 0:
            return {"success": False, "message": f"Stock inconsistente para {product['name']}."}

    # Guardar productos
    try:
        save_products(products)
    except Exception as e:
        return {"success": False, "message": f"Error guardando productos: {e}"}

    # Calcular totales carrito.
    subtotal = cart_total()
    total_final = apply_discount(subtotal)
    # Calcular descuento.
    discount_applied = subtotal >= MIN_AMOUNT
    discount_amount = round(subtotal - total_final,2) if discount_applied else 0

    # Guardar itams para historial.
    items = cart_items.copy()

    # Generar historial de compra.
    purchase_record = {
        "created_at": get_current_time(),
        "items": items,
        "subtotal": subtotal,
        "discount_applied": discount_applied,
        "discount_amount": discount_amount,      
        "total": total_final
    }
    
    # Registrar compra.
    if log_purchase(purchase_record):
        message = "Compra finalizada correctamente \ny registrada en el historial."
    else:
        message = "Compra finalizada, pero hubo un error \nal registrar en el historial."

    # Eliminar carrito.
    cart_items.clear()

    # Actualizar los cambios en los productos.
    get_products()
    return {
        "success": True,
        "subtotal": subtotal,
        "total_paid": total_final,
        "items": items,
        "discount_applied": discount_applied,
        "discount": DISCOUNT,
        "discount_amount": discount_amount,
        "message": message
    }
