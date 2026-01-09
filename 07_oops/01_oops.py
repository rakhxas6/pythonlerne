# =========================
# OOP CONCEPTS IN ONE FILE
# =========================

# -------------------------
# CLASS (Blueprint)
# -------------------------
# A class is a blueprint for creating objects
class Car:
    
    # CLASS VARIABLE
    # Shared by all objects of the class
    total_car = 0

    # CONSTRUCTOR
    # Runs automatically when object is created
    def __init__(self, brand, model):
        
        # ENCAPSULATION (Private Variables)
        # __ makes variables private (cannot be accessed directly)
        self.__brand = brand
        self.__model = model

        # Updating class variable
        Car.total_car += 1

    # GETTER METHOD
    # Used to access private data safely
    def get_brand(self):
        return self.__brand + " !"

    # NORMAL INSTANCE METHOD
    def full_name(self):
        return f"{self.__brand} {self.__model}"

    # METHOD (Will be overridden)
    def fuel_type(self):
        return "Petrol or Diesel"

    # STATIC METHOD
    # Does not need self or class variables
    @staticmethod
    def general_description():
        return "Cars are means of transport used throughout the world!"

    # PROPERTY DECORATOR
    # Allows method to be accessed like a variable
    @property
    def model(self):
        return self.__model


# -------------------------
# INHERITANCE (IS-A)
# ElectricCar IS A Car
# -------------------------
class ElectricCar(Car):

    # Using super() to call parent constructor
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    # METHOD OVERRIDING (Polymorphism)
    def fuel_type(self):
        return "Electric Charge"


# -------------------------
# OBJECT CREATION
# -------------------------
tesla = ElectricCar("Tesla", "Model Y", "85kWh")

# isinstance() → TYPE CHECKING
# print(isinstance(tesla, Car))         # True
# print(isinstance(tesla, ElectricCar)) # True


# -------------------------
# MULTIPLE INHERITANCE
# -------------------------
class Battery:
    def battery_info(self):
        return "This is battery"


class Engine:
    def engine_info(self):
        return "This is Engine"


# ElectricCarTwo inherits from multiple classes
class ElectricCarTwo(Battery, Engine, Car):
    pass


# -------------------------
# OBJECT OF MULTIPLE INHERITANCE CLASS
# -------------------------
my_new_tesla = ElectricCarTwo("Tesla", "Model S")

print(my_new_tesla.engine_info())   # From Engine class
print(my_new_tesla.battery_info())  # From Battery class
