from typing import Literal


class Product:
    ALL_CATEGORIES = ["Dairy", "Meat", "Vegetables", "Fruits"]

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def __str__(self):
        return (
            f"Category: "
            f"{self.category}. "
            f"Product {self.name.lower()}: "
            f"{self.price} UAH. "
            f"{self.quantity} in stock."
        )

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        self.quantity += other.quantity
        return self

    def __mul__(self, amount):
        amount = Product._validate_int(amount, "amount", "<=")
        self.quantity *= amount
        return self
#region properties
    @property
    def name(self):
        return self._name

    @property
    def price(self):
        return self._price

    @property
    def quantity(self):
        return self._quantity

    @property
    def category(self):
        return self._category
#endregion
#region setters
    @name.setter
    def name(self, name):
        if not isinstance(name, str):
            raise TypeError("Name must be a string")

        if not name.strip():
            raise ValueError("Name cannot be empty")

        self._name = name.strip()

    @price.setter
    def price(self, price):
        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise TypeError("Price must be a number")
        if price < 0:
            raise ValueError("Price cannot be negative")
        self._price = price

    @quantity.setter
    def quantity(self, quantity):
        quantity = Product._validate_int(quantity, "Quantity", "<")
        self._quantity = quantity

    @category.setter
    def category(self, category):
        if category in self.ALL_CATEGORIES:
            self._category = category
        else:
            raise ValueError(f"Category must be one of {self.ALL_CATEGORIES}")
#endregion

    @staticmethod
    def _validate_int(value, field_name, operator: Literal["<", "<="]):
        """Validates that value is a non-negative or positive integer depending on the operator given."""
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Not an integer")

        if operator == "<":
            if value < 0:
                raise ValueError(f"{field_name} can't be negative")
        elif operator == "<=":
            if value <= 0:
                raise ValueError(f"{field_name} can't be negative or equal to zero")
        else:
            raise ValueError(f"Operator must be one of '<', '<='")

        return value

    def increase_stock(self, amount):
        amount = Product._validate_int(amount, "Amount", "<=")
        self.quantity += amount

    def decrease_stock(self, amount):
        amount = Product._validate_int(amount, "Amount", "<=")
        if amount > self.quantity:
            raise ValueError("Amount can't be above quantity")

        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity







product1 = Product(
    "Milk",
    1500,
    10,
    "Dairy")
product2 = Product(
    "Chicken",
    1000,
    5,
    "Meat")





