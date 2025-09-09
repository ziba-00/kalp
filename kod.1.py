class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        print(f"ФИО: {self.__name}")

    def get_age(self):
        print(f"ФИО: {self.__age}")

class Student:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
        self.__work = "python"

    def get_name(self):
        print(f"ФИО: {self.__name}")

    def get_age(self):
        print(f"ФИО: {self.__age}")

class Employee(Person, Student):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.__work = "IT"

    def get_work(self):
        print(f"ФИО: {self.__work}")

tom = Employee("Tom", 18)

tom.get_age()
tom.get_work()
tom.get_name()
