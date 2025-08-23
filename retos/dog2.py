class dog:
    def __init__(self, name, age, race):
        self.name = name
        self.age = age 
        self.race = race 
    def fetch(self, item):
        print(f"{self.name} fetched the {item}")

if __name__ == "__main__":
    zeus= dog("zeus",4,"bulldog")
    zeus.fetch("ball")




