class Product:
    ALL_CATEGORIES = ["Diary", "Meat", "Vegetables", "Fruits"]

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not isinstance(name, str):
            raise TypeError("Name must be a string")

        if not name.strip():
            raise ValueError("Name cannot be empty")
        else:
            self._name = name

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if price < 0 or isinstance(price, bool):
            raise ValueError("Price can't be negative")
        self._price = price

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, quantity):
        if quantity < 0 or isinstance(quantity, (bool, float)):
            raise ValueError("Quantity can't be negative")
        self._quantity = quantity

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, category):
        if category in self.ALL_CATEGORIES:
            self._category = category
        else:
            raise ValueError(f"Category must be one of {self.ALL_CATEGORIES}")

    def increase_stock(self, amount):
        if amount <= 0 or isinstance(amount, (bool, float)):
            raise ValueError("Amount can't be negative or equal to zero")
        self.quantity += amount

    def decrease_stock(self, amount):
        if amount <= 0 or isinstance(amount, (bool, float)):
            raise ValueError("Amount can't be negative or equal to zero")
        if amount > self.quantity:
            raise ValueError("Amount can't be above quantity")

        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"Category: {self.category}. Product {self.name.lower()}: {self.price } UAH. {self.quantity} in stock."

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.category == other.category

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.quantity < other.quantity

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.quantity + other.quantity

    def __mul__(self, amount):
        if amount <= 0 or isinstance(amount, (bool, float)):
            raise ValueError("Amount can't be negative or equal to zero")
        return self.quantity * amount




product1 = Product(
    "Milk",
    1500,
    10,
    "Diary")
product2 = Product(
    "Chicken",
    1000,
    5,
    "Meat")# Порівняння





