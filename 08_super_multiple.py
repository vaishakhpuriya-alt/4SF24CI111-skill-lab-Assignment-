# 8. Using super() in Multiple Inheritance

class Person:
    def __init__(self, name, **kw):
        self.name = name
        super().__init__(**kw)

class Employee:
    def __init__(self, employee_id, **kw):
        self.employee_id = employee_id
        super().__init__(**kw)

class Manager(Person, Employee):
    pass

m = Manager(name="Bob", employee_id="E42")
print(m.name)
print(m.employee_id)
