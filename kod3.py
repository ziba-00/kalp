class Employee:
    def __init__(self, name, position, salary):
        self._name = name
        self.__position = position
        self.__salary = salary

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, position):
        self.__position = position

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, salary):
        if salary < 10000:
            print("Hata: Maaş 10000 TL'den az olamaz.")
        else:
            self.__salary = salary

    def display_info(self):
        print(f"Adı: {self._name}")
        print(f"Pozisyonu: {self.__position}")
        print(f"Maaşı: {self.__salary} TL")

employee1 = Employee("mehmet", "stajyer", "15000")
employee2 = Employee("ahmet", 2, "15000")

employee1.display_info()
employee2.display_info()

