# 1
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Mening ismim: {self.name}")
        print(f"Mening yoshim: {self.age}")

a = Student("Bunyod", 16)
a.introduce()

# 2
class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def info(self):
        print(f"Bu: {self.model}")
        print(f"rangi: {self.color}")

a = Car("Cobalt", "oq")
a.info()
