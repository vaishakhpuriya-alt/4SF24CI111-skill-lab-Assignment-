# 10. Abstract Base Class with Abstract Methods

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car: vroom vroom!")

class Bike(Vehicle):
    def start_engine(self):
        print("Bike: brap brap!")

Car().start_engine()
Bike().start_engine()

# Trying to instantiate the abstract class directly raises TypeError
try:
    v = Vehicle()
except TypeError as e:
    print(f"Cannot instantiate Vehicle: {e}")
