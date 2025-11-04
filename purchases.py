"""
purchases.py
---------
Funciones para el manejo del historial de compras.
"""
from pathlib import Path
import json
import datetime

# Ruta del archivo de compras.
PURCHASES_PATH = Path("files") / "purchases.json"


def get_current_time():
    """
    Obtener la fecha y hora actual.

    Return:
        str: Cadena de texto con la fecha y hora actual.
    """
    # fecha actual.
    return datetime.datetime.now().isoformat()


def load_purchases():
    """
    Cargar el historial de compras desde PURCHASES_PATH. Si no existe, retorna una lista vacía.

    Return:
        list: Lista de diccionarios de compras.
    """
    # Validar ruta.
    PURCHASES_PATH.parent.mkdir(exist_ok=True)
    
    # Crear archivo si no existe.
    if not PURCHASES_PATH.exists():
        return []

    # Cargar compras desde JSON.
    try:
        with PURCHASES_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
            # Asegurar que data es una lista (puede ser None si el archivo está vacío o mal formado)
            return data if isinstance(data, list) else [] 
    except (json.JSONDecodeError, OSError):
        print(f"\n❌ Error: El archivo '{PURCHASES_PATH}' contiene JSON mal formado y no se pudo cargar.")
        return []


def save_purchases(purchases):
    """
    Guarda la lista completa del historial de compras en formato JSON.
    Crea la carpeta si no existe.

    Args:
        purchases (list): La lista completa del historial de compras.
    """

    # Validar ruta compras.
    PURCHASES_PATH.parent.mkdir(exist_ok=True)

    # Guardar las compras en el JSON.
    try:
        with PURCHASES_PATH.open("w", encoding="utf-8") as f:
            # Uso la variable 'purchases' que es más estándar.
            json.dump(purchases, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"❌ Error al guardar compras en '{PURCHASES_PATH}': {type(e).__name__} - {e}")


def log_purchase(purchase_data):
    """
    Registrar una nueva compra en el historial.

    Args:
        purchase_data (dict): Un diccionario con los datos de la compra a registrar.

    Return:
        bool: True si el registro fue exitoso, False si falló.
    """
    try:
        # Cargar historial existente.
        history = load_purchases()

        # Añadir la nueva compra.
        history.append(purchase_data)

        # Guardar el historial actualizado.
        save_purchases(history)
        return True
    except Exception as e:
        print(f"❌ Error al registrar la compra en el historial: {e}")
        return False