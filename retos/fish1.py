import logging

# Configuración básica del logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class fish:
    def __init__(self, name, age, species):
     self.name = name
     self.age = age 
     self.species = species
     logging.info(f"a fish called has been created {self.name} from age {self.age} and of species {self.species}.")
    def swim (self):
       print(f"{self.name} is swinning gracefull in the water") 

if __name__ == "__main__":
    nemo = fish("Nemo", 2, "Clownfish")
    nemo.swim()