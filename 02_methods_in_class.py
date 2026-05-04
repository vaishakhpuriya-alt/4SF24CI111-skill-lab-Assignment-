# 2. Methods in Class

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print(f"{self.make} {self.model}'s engine has started!")

my_car = Car("Honda", "Civic", 2021)
my_car.start_engine()
