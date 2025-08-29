class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Inherited Class
class Smartphone(Device):
    def __init__(self, brand, model, storage, price):
        super().__init__(brand, model)
        self.__storage = storage  # Encapsulated attribute
        self.price = price

    # Getter for encapsulated attribute
    def get_storage(self):
        return self.__storage

    # Setter for encapsulated attribute
    def set_storage(self, storage):
        if storage > 0:
            self.__storage = storage

    def phone_details(self):
        return f"{self.device_info()} with {self.__storage}GB storage costs ${self.price}"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 1200)
phone2 = Smartphone("Apple", "iPhone 15", 512, 1500)

print(phone1.phone_details())
print(phone2.phone_details())

# polymorphism
class Vehicle:
    def move(self):
        pass  # Placeholder method

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Using Polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Each class defines move() differently
