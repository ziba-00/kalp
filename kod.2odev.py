class Vehicle:
    def __init__(self, brand, max_speed):
        self.brand = brand
        self.max_speed = max_speed

    def info(self):
        print(f"marka: {self.brand}")
        print(f"max speed: {self.max_speed} km/s")

class Car(Vehicle):
    def __init__(self, brand, max_speed, trunk_volume):
        super().__init__(brand, max_speed)
        self.trunk_volume = trunk_volume

    def info(self):
        print(f"marka: {self.brand}")
        print(f"max speed: {self.max_speed} km/s")
        print(f"bagaj hacmi: {self.trunk_volume} litre")

class Motorcycle(Vehicle):
    def __init__(self, brand, max_speed, has_sidecar):
        super().__init__(brand, max_speed)
        self.has_sidecar = has_sidecar

    def info(self):
        print(f"marka: {self.brand}")
        print(f"max speed: {self.max_speed} km/s")
        print(f"has_sidecar: {self.has_sidecar}")

car1 = Car("Toyota", "180", 450)
car2 = Car("BMW", "240", 500)
print("\ncar info: ")
car1.info()
car2.info()

motor1 = Motorcycle("Yamaha", "220", False)
print("\nmotor info: ")
motor1.info()

