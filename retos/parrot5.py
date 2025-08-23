class bird:
    def __init__(self, name):
        self.name = name

class parrot(bird):
    def talk(self):
        print(f"{self.name} say: hello, i am a parrot")
if __name__ == "__main__":
    parrot = parrot("pepe")
    parrot.talk()