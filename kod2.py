class Product:
    def __init__(self, name, price, quantity):
        self.__name = name               # Ürün adı
        self.__price = price             # Ürün fiyatı
        self.__quantity = quantity       # Ürün miktarı

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price <= 0:
            print("hata: fiyat negatif olamaz")
        self.__price = price

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, quantity):
        if quantity < 0:
            print("Hata: Miktar negatif olamaz.")
        else:
            self.__quantity = quantity

    def get_total_cost(self):
        return self.__price * self.__quantity

urun1 = Product("book", 200, 1)
print(f"{urun1.name}: {urun1.price}TL * {urun1.quantity} = {urun1.get_total_cost()}TL")
urun2 = Product("pen", 100, 1)
print(f"{urun2.name}: {urun2.price}TL * {urun2.quantity} = {urun2.get_total_cost()}TL")
urun1.price = 500
print(f"{urun1.name}: {urun1.price}TL")
urun2.quantity= 5
print(f"{urun2.name}: {urun2.price}TL")