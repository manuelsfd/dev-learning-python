from decimal import Decimal
from django.db import models


class Product:
    """Clase Python pura — sin Django."""

    def __init__(self, name: str, price: Decimal):
        self.name = name
        self._price = price
        self._discount = Decimal("0")

    @property
    def price(self) -> Decimal:
        return self._price

    @price.setter
    def price(self, value: Decimal) -> None:
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    @property
    def discount(self) -> Decimal:
        return self._discount

    @discount.setter
    def discount(self, value: Decimal) -> None:
        if value < 0:
            raise ValueError("Discount cannot be negative")
        if value > 100:
            raise ValueError("Discount cannot exceed 100")
        self._discount = value

    @discount.deleter
    def discount(self) -> None:
        self._discount = Decimal("0")

    @property
    def final_price(self) -> Decimal:
        return self._price - (self._price * self._discount / Decimal("100"))


class Order(models.Model):
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax_rate = models.DecimalField(max_digits=4, decimal_places=4, default=0)

    @property
    def total(self) -> Decimal:
        return self.subtotal + (self.subtotal * self.tax_rate)

    @property
    def is_taxable(self) -> bool:
        return self.tax_rate > 0

    class Meta:
        app_label = "contenttypes"
