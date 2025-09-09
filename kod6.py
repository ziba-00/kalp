class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius

    @property
    def celsius(self):
        return self.__celsius
    @celsius.setter
    def celsius(self, celsius):
        self.__celsius = celsius

    @property
    def fahrenheit(self):
        return self.__celsius * 9 / 5 + 32

temperature = Temperature(25)
print(temperature.fahrenheit)
print(temperature.celsius)