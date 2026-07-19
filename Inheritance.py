class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def eat(self):
        print(f"{self.name} is eating and age is {self.age}")
        
    def sleep(self):
        print(f"{self.name} is sleeping and age is {self.age}")
        

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name,age)
        self.breed = breed
    
    def bark(self):
        print("Dog is barking")
        
    def display(self):
        print(f"Dog name is {self.name} and age is {self.age} and breed is {self.breed}")
        

d = Dog("happy",5,"german")
d.bark()
d.eat()
d.sleep()

d.display()


