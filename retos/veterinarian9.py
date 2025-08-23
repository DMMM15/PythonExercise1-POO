class Animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species

class Veterinarian:
    def __init__(self, name):
        self.name = name

    def checkup(self,animal):
        print(f"{self.name} is performing a checkup on {animal.name} the {animal.species}")

if __name__ == "__main__":
    dog = Animal("zeus", "bulldog") 
    cat = Animal("lulu", "persa")
    vet = Veterinarian("mateo")
    vet.checkup(dog)
    vet.checkup(cat)
    