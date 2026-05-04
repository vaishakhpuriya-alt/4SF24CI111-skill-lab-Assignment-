# 4. Single Inheritance - Basic

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, species="Canis lupus familiaris")
        self.breed = breed

d = Dog("Buddy", "Labrador")
print(d.name)
print(d.species)
print(d.breed)
