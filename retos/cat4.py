class cat:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        print(f"{self.name} is sleeping")
if __name__ == "__main__":
    cat = cat("gabriel")
    cat.sleep()          