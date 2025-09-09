class Animal:
    def __init__(self, name, species):
        self.__name = name
        self.__species = species

    def get_name(self):
        print(f"isim: {self.__name}")

    def get_species(self):
        print(f"tür: {self.__species}")


class Mammal(Animal):
    def __init__(self, name, species, fur_color, wing_span):
        super().__init__(name, species)
        self.__fur_color = fur_color
        self.__wing_span = wing_span

    def fur_color(self):
        print(f"renk: {self.__fur_color}")

    def wing_span(self):
        print(f"kanat acikligi : {self.__wing_span}")

dog = Mammal(name="Dog", species="pitbul", fur_color="black", wing_span=0)
dog.get_name()
dog.fur_color()
dog.wing_span()
dog.get_species()


