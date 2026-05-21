# test_models.py
import pytest
from decimal import Decimal
from models import Product, Order


# ── Product — precio y descuento ──────────────────────────────────────────


def test_product_price_getter():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    assert p.price == Decimal("1000.00")


def test_product_price_setter_valid():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    p.price = Decimal("1200.00")
    assert p.price == Decimal("1200.00")


def test_product_price_setter_negative_raises():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    with pytest.raises(ValueError, match="negative"):
        p.price = Decimal("-50.00")


def test_product_price_setter_zero_is_valid():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    p.price = Decimal("0.00")
    assert p.price == Decimal("0.00")


def test_product_discount_getter_default():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    assert p.discount == Decimal("0")


def test_product_discount_setter_valid():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    p.discount = Decimal("10")
    assert p.discount == Decimal("10")


def test_product_discount_setter_above_100_raises():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    with pytest.raises(ValueError, match="100"):
        p.discount = Decimal("101")


def test_product_discount_setter_negative_raises():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    with pytest.raises(ValueError, match="negative"):
        p.discount = Decimal("-5")


def test_product_discount_deleter_resets_to_zero():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    p.discount = Decimal("20")
    del p.discount
    assert p.discount == Decimal("0")


def test_product_final_price_no_discount():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    assert p.final_price == Decimal("1000.00")


def test_product_final_price_with_discount():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    p.discount = Decimal("10")  # 10% off
    assert p.final_price == Decimal("900.00")


def test_product_final_price_is_readonly():
    p = Product(name="Laptop", price=Decimal("1000.00"))
    with pytest.raises(AttributeError):
        p.final_price = Decimal("500.00")


# ── Order — propiedad calculada en modelo Django ──────────────────────────


@pytest.mark.django_db
def test_order_total_calculated():
    order = Order()
    order.subtotal = Decimal("500.00")
    order.tax_rate = Decimal("0.16")
    assert order.total == Decimal("580.00")


@pytest.mark.django_db
def test_order_total_is_readonly():
    order = Order()
    with pytest.raises(AttributeError):
        order.total = Decimal("999.00")


@pytest.mark.django_db
def test_order_is_taxable_true():
    order = Order()
    order.subtotal = Decimal("500.00")
    order.tax_rate = Decimal("0.16")
    assert order.is_taxable is True


@pytest.mark.django_db
def test_order_is_taxable_false():
    order = Order()
    order.subtotal = Decimal("500.00")
    order.tax_rate = Decimal("0.00")
    assert order.is_taxable is False
