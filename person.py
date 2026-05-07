class Person:
    def __init__(self, name, age):
        self.name = name  
        self.age = age    

    def introduce(self):
        print(f"Hi, I am {self.name} and I am {self.age} years old.")

    def display(self):
        print(f"Name: {self.name} | Age: {self.age}")

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"
