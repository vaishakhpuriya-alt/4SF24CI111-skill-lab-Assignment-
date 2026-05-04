# 3. Class with Constructor

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Alice", 20)
print(s.name)
print(s.age)
