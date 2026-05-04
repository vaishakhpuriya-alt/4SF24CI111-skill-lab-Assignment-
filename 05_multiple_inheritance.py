# 5. Multiple Inheritance - Basic

class Walker:
    def walk(self):
        print("Walking steadily...")

class Runner:
    def run(self):
        print("Running at full speed!")

class Athlete(Walker, Runner):
    pass

a = Athlete()
a.walk()
a.run()
