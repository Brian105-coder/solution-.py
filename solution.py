# Base class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Vehicle is moving...")


# Subclass Car
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)  # Call parent constructor
        self.fuel_type = fuel_type

    def move(self):
        print(f"{self.brand} {self.model} is driving on the road 🚗")


# Subclass Plane
class Plane(Vehicle):
    def __init__(self, brand, model, capacity):
        super().__init__(brand, model)
        self.capacity = capacity

    def move(self):
        print(f"{self.brand} {self.model} is flying in the sky ✈️")


# Subclass Boat
class Boat(Vehicle):
    def __init__(self, brand, model, length):
        super().__init__(brand, model)
        self.length = length

    def move(self):
        print(f"{self.brand} {self.model} is sailing on water 🚤")


# Test polymorphism
vehicles = [
    Car("Toyota", "Corolla", "Petrol"),
    Plane("Boeing", "747", 660),
    Boat("Yamaha", "WaveRunner", 12)
]

for v in vehicles:
    v.move()
