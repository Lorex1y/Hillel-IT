class Item:
    def __init__(self, name, price, description, dimensions):
        self.name = name
        self.price = price
        self.description = description
        self.dimensions = dimensions

    def __str__(self):
        return f"{self.name}, price: {self.price} "


class User:

    def __init__(self, name, surname, numberphome):
        self.name = name
        self.surname = surname
        self.numberphome = numberphome

    def __str__(self):
        return f"{self.name} {self.surname} {self.numberphome}"


class Purchase:

    def __init__(self, user):
        self.user = user
        self.products = {}
        self.total = 0

    def add_item(self, item, cnt):
        if item.__str__() in self.products:
            self.products[item.__str__()] += cnt
        else:
            self.products[item.__str__()] = cnt

        self.total += item.price * cnt

    def cart_clear(self):
        self.products.clear()
        self.total = 0

    def __str__(self):
        return f"{self.user.name} \n {self.products}"

    def get_total(self):
        return self.total


laptop = Item("asus", 1200, "gaming", "medium")
mouse = Item("logitech", 40, "gaming", "small")
keyboard = Item("razer", 80, "gaming", "medium")

oleg = User("Oleg", "Sarayev", 123456789)

purchase1 = Purchase(oleg)

purchase1.add_item(laptop, 2)
purchase1.add_item(mouse, 1)

assert purchase1.get_total() == 2440
print(f"{purchase1}, Total: {purchase1.get_total()}")

purchase1.add_item(mouse, 3)
purchase1.add_item(keyboard, 1)

assert purchase1.get_total() == 2640
print(f"{purchase1}, Total: {purchase1.get_total()}")

purchase1.cart_clear()
assert purchase1.get_total() == 0
print(f"{purchase1}, Total: {purchase1.get_total()}")










