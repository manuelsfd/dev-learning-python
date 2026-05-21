# context_managers.py
from contextlib import contextmanager
from decimal import Decimal


class Producto:
    """Clase Python pura usada en los tests. No la modifiques."""

    def __init__(self, nombre: str, precio: Decimal, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __repr__(self):
        return f"Producto(nombre={self.nombre!r}, precio={self.precio}, stock={self.stock})"


# Tu implementación va aquí abajo (paso 7)
@contextmanager
def auditar_cambios(obj):
    # Snapshot de atributos públicos al entrar
    snapshot = {k: v for k, v in vars(obj).items() if not k.startswith("_")}

    try:
        yield obj
    except Exception:
        raise  # re-lanzar sin tocar nada
    else:
        # Solo corre si el bloque with terminó sin excepción
        for campo, old_val in snapshot.items():
            new_val = getattr(obj, campo)
            if new_val != old_val:
                print(f"{campo}: {old_val} → {new_val}")
