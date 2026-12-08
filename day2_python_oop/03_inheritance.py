class Vehicle:
    def __init__(self, brand: str, wheels: int):
        self.brand = brand
        self.wheels = wheels

    def start(self):
        return f"{self.brand} is starting"

    def __str__(self):
        return f"Vehicle(brand={self.brand}, wheels={self.wheels})"

class Car(Vehicle):
    def __init__(self, brand: str, seats: int):
        super().__init__(brand, wheels=4)
        self.seats = seats

    def __str__(self):
        return f"Car(brand={self.brand}, wheels={self.wheels}, seats={self.seats})"

class Bike(Vehicle):
    def __init__(self, brand: str, has_gear: bool):
        super().__init__(brand, wheels=2)
        self.has_gear = has_gear

    def __str__(self):
        return f"Bike(brand={self.brand}, wheels={self.wheels}, has_gear={self.has_gear})"

audi = Car(brand='Audi', seats=5)
yamaha = Bike(brand='Yamaha', has_gear=True)

print(audi)
print(audi.start())
print(yamaha)
print(yamaha.start())
print(isinstance(audi, Vehicle))