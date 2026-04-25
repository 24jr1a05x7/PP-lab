Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> class Product:
    def __init__(self, name, amount, price):
        self.name = name
        self.amount = amount
        self.price = price

    def get_price(self, quantity):
        if quantity < 10:
            total = quantity * self.price
        elif 10 <= quantity < 100:
            total = quantity * self.price * 0.9   # 10% discount
        else:
            total = quantity * self.price * 0.8   # 20% discount
        return total

    def make_purchase(self, quantity):
        if quantity <= self.amount:
            self.amount -= quantity
            print(f"Purchase successful! Remaining stock: {self.amount}")
        else:
            print("Not enough stock available.")
