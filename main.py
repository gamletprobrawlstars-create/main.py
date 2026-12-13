
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        print(f"Товар: {self.name}")
        print(f"Ціна: {self.price} грн")
        print(f"В наявності: {self.stock} шт.")


class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        if quantity <= 0:
            print("Кількість має бути більшою за 0!")
            return

        if product.stock < quantity:
            print("Недостатньо товару на складі!")
            return

        self.items[product] = self.items.get(product, 0) + quantity
        product.stock -= quantity

        print(f"{product.name} додано до кошика!")

    def remove_product(self, product):
        if product in self.items:
            product.stock += self.items[product]
            del self.items[product]
            print(f"{product.name} видалено з кошика!")
        else:
            print("Товар не знайдено в кошику!")

    def show_cart(self):
        if not self.items:
            print("Кошик порожній!")
            return

        print("\nВаш кошик:")

        for product, quantity in self.items.items():
            print(
                f"{product.name} - {quantity} шт. "
                f"по {product.price} грн"
            )

        print(f"Загальна сума: {self.total_price()} грн")

    def total_price(self):
        total = 0

        for product, quantity in self.items.items():
            total += product.price * quantity

        return total


product1 = Product("Ноутбук", 25000, 5)
product2 = Product("Телефон", 15000, 10)
product3 = Product("Навушники", 2000, 20)

cart = Cart()

while True:
    print("\n=== ONLINE SHOP ===")
    print("1. Показати товари")
    print("2. Додати товар до кошика")
    print("3. Видалити товар з кошика")
    print("4. Показати кошик")
    print("5. Вийти")

    choice = input("Оберіть дію: ")

    if choice == "1":
        product1.show_info()
        product2.show_info()
        product3.show_info()

    elif choice == "2":
        name = input("Введіть назву товару: ")
        quantity = int(input("Введіть кількість: "))

        if name == "Ноутбук":
            cart.add_product(product1, quantity)
        elif name == "Телефон":
            cart.add_product(product2, quantity)
        elif name == "Навушники":
            cart.add_product(product3, quantity)
        else:
            print("Такого товару немає!")

    elif choice == "3":
        name = input("Введіть назву товару: ")

        if name == "Ноутбук":
            cart.remove_product(product1)
        elif name == "Телефон":
            cart.remove_product(product2)
        elif name == "Навушники":
            cart.remove_product(product3)
        else:
            print("Такого товару немає!")

    elif choice == "4":
        cart.show_cart()

    elif choice == "5":
        print("Дякуємо за покупки!")
        break

    else:
        print("Неправильний вибір!")
