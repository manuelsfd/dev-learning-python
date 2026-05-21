# test_context_managers.py
import pytest
from decimal import Decimal
from context_managers import Producto, auditar_cambios

# ── Test 1: el bloque recibe el objeto ────────────────────────────────────


def test_auditar_yields_the_object():
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)
    with auditar_cambios(p) as obj:
        assert obj is p


# ── Test 2: un campo cambia → se imprime ─────────────────────────────────


def test_auditar_logs_single_changed_field(capsys):
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with auditar_cambios(p) as obj:
        obj.precio = Decimal("1200.00")

    captured = capsys.readouterr()
    assert "precio" in captured.out
    assert "1000.00" in captured.out
    assert "1200.00" in captured.out


# ── Test 3: sin cambios → sin output ─────────────────────────────────────


def test_auditar_no_changes_produces_no_output(capsys):
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with auditar_cambios(p) as obj:
        pass

    captured = capsys.readouterr()
    assert captured.out == ""


# ── Test 4: varios campos cambian → todos se imprimen ────────────────────


def test_auditar_logs_multiple_changed_fields(capsys):
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with auditar_cambios(p) as obj:
        obj.precio = Decimal("900.00")
        obj.stock = 5

    captured = capsys.readouterr()
    assert "precio" in captured.out
    assert "stock" in captured.out


# ── Test 5: campo que no cambia → NO se imprime ──────────────────────────


def test_auditar_does_not_log_unchanged_fields(capsys):
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with auditar_cambios(p) as obj:
        obj.precio = Decimal("900.00")
        # stock no se toca

    captured = capsys.readouterr()
    assert "stock" not in captured.out
    assert "nombre" not in captured.out


# ── Test 6: excepción → se re-lanza ──────────────────────────────────────


def test_auditar_reraises_exception():
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with pytest.raises(ValueError, match="error de prueba"):
        with auditar_cambios(p) as obj:
            raise ValueError("error de prueba")


# ── Test 7: excepción → no se imprime nada ───────────────────────────────


def test_auditar_no_output_on_exception(capsys):
    p = Producto(nombre="Laptop", precio=Decimal("1000.00"), stock=10)

    with pytest.raises(ValueError):
        with auditar_cambios(p) as obj:
            obj.precio = Decimal("900.00")  # cambio realizado antes del error
            raise ValueError("fallo a mitad")

    captured = capsys.readouterr()
    assert captured.out == ""
