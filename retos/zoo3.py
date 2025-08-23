class zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def show_animals(self):
        for animal in self.animals:
            animal_type = type(animal).__name__
            name = getattr(animal, 'name','Unknown')
            print(f"{animal_type}: {name}")

class dog:
    def __init__(self, name):
        self.name = name
class cat:
    def __init__(self, name):
        self.name = name
class bird:
    def __init__(self, name):
        self.name = name
dog1 = dog("zeus")
cat1 = cat("gabriel")
bird1 = bird("periquito")

zoo = zoo()
zoo.add_animal(dog1)
zoo.add_animal(cat1)
zoo.add_animal(bird1)

zoo.show_animals()
