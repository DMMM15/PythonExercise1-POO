class Dog:
    def __init__(self, name, age):
        self.name = name 
        self.age = age

    def compare_age(self,other_dog):
        if self.age > other_dog.age:
            print(f"{self.name} is older than {other_dog.name}")
        elif self.age < other_dog.age:
            print(f"{other_dog.name} is older than {self.name}")
        else:
            print(f"{self.name} and {other_dog.name} are the same age")

if __name__ == "__main__":
    dog1 = Dog("zeus", 6)
    dog2 = Dog("pepe", 4)
    dog3 = Dog("leon", 8) 
    dog1.compare_age(dog2)
    dog2.compare_age(dog3)
    dog3.compare_age(dog1)          
                 

