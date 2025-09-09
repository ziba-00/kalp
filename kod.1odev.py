class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_name(self):
        print(f"isim: {self.name}")
    def get_price(self):
        print(f"fiyat: {self.price} TL")

class PhysicalProduct(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight

    def get_weight(self):
        print(f"kg: {self.weight} kg")

    @property
    def shipping_cost(self):
        return self.weight * 10

class DigitalProduct(Product):
    def __init__(self, name, price, file_size, download_link):
        super().__init__(name, price)
        self.file_size = file_size
        self.download_link = download_link

    def get_file_size(self):
        print(f"file size: {self.file_size} MB")

    def get_download_link(self):
        print(f"link: {self.download_link}")

melon = PhysicalProduct(name ="melon", price = 100, weight = 3)
print("Physical Product: ")
melon.get_name()
melon.get_price()
melon.get_weight()
print(f"shipping cost: {melon.shipping_cost} TL\n")

ebook = DigitalProduct("ebook",
                       500,
                       40,
                       "https://www.ebook.com/")
print("Digital Product: ")
ebook.get_name()
ebook.get_price()
ebook.get_file_size()
ebook.get_download_link()