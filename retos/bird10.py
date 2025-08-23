class Bird:
    def __init__(self,name,species):
        self.name = name
        self.species = species

    def migrate(self, destination):
        print(f"{self.name} the {self.species} is migrating to {destination}")
        
if __name__ == "__main__":
    bird1 = Bird("pepe","pigeon")
    bird2 = Bird("nefesto","parrot")
    bird1.migrate("united states")
    bird2.migrate("colombia")


        