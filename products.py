"""
products.py
---------
Funciones para el manejo de los productos.
"""
from pathlib import Path
import json

# Ruta de productos.
PRODUCTS_PATH = Path("files") / "products.json"

# Variable global productos.
products = None


def load_products():
    """
    Cargar productos desde PRODUCTS_PATH si no existe crea uno inicial.

    Return:
        list: Lista de diccionarios de productos.
    """
    # Validar ruta productos.
    PRODUCTS_PATH.parent.mkdir(exist_ok=True)

    # Crear productos si no existen.
    if not PRODUCTS_PATH.exists():
        initial = [
            {"id": 1, "name": "Camisa", "price": 25.5, "stock": 40},
            {"id": 2, "name": "Pantalón", "price": 50.0, "stock": 30},
            {"id": 3, "name": "Zapatos", "price": 75.99, "stock": 20},
            {"id": 4, "name": "Medias", "price": 15.99, "stock": 30},
            {"id": 5, "name": "Gorra", "price": 10, "stock": 25},
        ]
        # Guardar productos en JSON.
        save_products(initial)
        # Retornar productos iniciales
        return initial

    # Cargar productos desde JSON.
    try:
        with PRODUCTS_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except (json.JSONDecodeError, OSError):
        print(f"\n❌ Error: El archivo '{PRODUCTS_PATH}' contiene JSON mal formado y no se pudo cargar.")
        return []


def save_products(products):
    """
    Guardar la lista de productos en formato JSON.

    Args:
        products (list): La lista de productos a guardar.
    """
    # Validar ruta productos.
    PRODUCTS_PATH.parent.mkdir(exist_ok=True)

    # Guardar los productos en el JSON.
    try:
        with PRODUCTS_PATH.open("w", encoding="utf-8") as f:
            json.dump(products, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"❌ Error al guardar productos en '{PRODUCTS_PATH}': {type(e).__name__} - {e}")


def get_products():
    """
    Obtener la lista de productos.

    Return:
        list: Lista de diccionarios de productos.
    """
    global products

    # Validar productos.
    if products is None:
        products = load_products()
    return products


def find_product(products_list, product_id):
    """
    Buscar un producto por id dentro de la lista de productos.

    Args:
        products_list (list): La lista donde buscar.
        product_id (int): ID del producto a buscar.

    Return:
        dict or None: El diccionario del producto o None si no se encuentra.
    """
    # Validar productos.
    if not products_list:
        return None

    # Buscar producto por ID.
    for product in products_list:
        if product.get("id") == product_id:
            return product

    return None


def reduce_stock(products_list, product_id, qty):
    """
    Disminuye el stock del producto.

    Args:
        products_list (list): Lista de diccionarios de productos.
        product_id (int): ID del producto cuyo stock se debe reducir.
        qty (int): Cantidad a reducir.

    Return:
        bool: True si el stock se redujo con éxito, False en caso contrario.
    """
    # Buscar producto por ID.
    product = find_product(products_list, product_id)
    
    # Validar producto y cantidad.
    if not product or qty <= 0:
        return False
    
    # Validar stock.
    if product.get("stock", 0) >= qty:
        product["stock"] = product.get("stock", 0) - qty
        return True
    # Stock insuficiente.
    return False


def increase_stock(products_list, product_id, qty):
    """
    Aumenta stock del producto.

    Args:
        products_list (list): Lista de diccionarios de productos.
        product_id (int): ID del producto cuyo stock se debe aumentar.
        qty (int): Cantidad a aumentar.

    Return:
        bool: True si el stock se aumentó con éxito, False en caso contrario 
    """
    # Buscar producto por ID.
    product = find_product(products_list, product_id)
    
    # Validar producto y cantidad.
    if not product or qty <= 0:
        return False

    # Aumentar stock.
    product["stock"] = product.get("stock", 0) + qty
    return True
