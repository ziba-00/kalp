class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def display_info(self):
        print(f"name: {self.name}, Tür: {self.species}")

class Mammal(Animal):
    def __init__(self, name, species, fur_color):
        super().__init__(name, species)
        self.fur_color = fur_color

    def display_info(self):
        super().display_info()
        print(f"fur color: {self.fur_color}")

class Bird(Animal):
    def __init__(self, name, species, wing_span):
        super().__init__(name, species)
        self.wing_span = wing_span

    def display_info(self):
        super().display_info()
        print(f"wing span: {self.wing_span} cm")

# Hayvan nesneleri oluşturma
lion = Mammal("Aslan", "Memeli", "Sarı")
eagle = Bird("Kartal", "Kuş", 200)

# Bilgileri yazdırma
print("Memeli Bilgileri:")
lion.display_info()
print("\nKuş Bilgileri:")
eagle.display_info()