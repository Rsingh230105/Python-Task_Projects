from abc import ABC, abstractmethod

# ==========================================================
# ABSTRACT CLASS
# WHY?
# A generic "Person" should never be created directly because
# every person in our system must have a specific role.
# So we make Person an Abstract Base Class.
# ==========================================================
class Person(ABC):
    
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        
    # Every child class Must define its own role
    @abstractmethod
    def get_role(self):
        pass
    
    @abstractmethod
    def display_info(self):
        pass

# ==========================================================
# Rider inherits Person
# WHY?
# Rider already has name and phone.
# No need to rewrite common code.
# ==========================================================

class Rider(Person):
    
    def get_role(self):
        return "Rider"
    
    # POLYMORPHISM
    # same method name as Driver but different output
    def display_info(self):
        print(f"Rider Name : {self.name}")
        print(f"Phone : {self.phone}")
        
#Driver inherits Person
class Driver(Person):
    
    def __init__(self, name, phone, vehicle_number):
        super().__init__(name, phone)
        self.vehicle_number = vehicle_number
        
    def get_role(self):
        return "Driver"
    
    # POLYMORPHISM
    # same method name as Rider but different behavior
    def display_info(self):
        print(f"Driver Name : {self.name}")
        print(f"Phone : {self.phone}")
        print(f"Vehicle Number : {self.vehicle_number}")


r1 = Rider("Raj","7879997120")
d1 = Driver("ram","1234567890","MP09AB1234")

r1.display_info()
print()
d1.display_info()