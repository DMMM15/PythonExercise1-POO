class animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species

    def eat(self):
            print(f"{self.name} the {self.species} is eating")

class owner:
     def __init__(self,name):
          self.name = name 
          self.animals = []

     def add_animals(self,animal):
          self.animals.append(animal)
          print(f"{animal.name} has been added to {self.name}´s animals")

     def feed_animals(self):
          if not self.animals:
               print(f"{self.name} has no animals to feed ")
          else:
               print(f"{self.name} is feeding all the animals")
               for animal in self.animals:
                    animal.eat()

if __name__ == "__main__":
     dog = animal("zeus","bulldog")
     cat = animal("garfield", "criollo")
     owner = owner ("Mateo")
     owner.add_animals(dog)
     owner.add_animals(cat)
     owner.feed_animals()


