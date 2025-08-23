class eagle:
    def __init__(self,name,altitude=0):
        self.name = name 
        self.altitude = altitude

    def fly(self, meters):
        self.altitude += meters 
        print(f"{self.name} is flying and now it is {self.altitude} meters high")

    def show_altitude(self):
        print(f"{self.name} is at {self.altitude} meters high")    

if __name__ == "__main__":
    eagle = eagle("aguila real")
    eagle.fly(150)
    eagle.show_altitude()