class Person:
    """Parent class — shared data and behaviour for all people in the school"""

    def __init__(self, name, age):
        self.name = name  # public — no underscore
        self.age = age    # public — no underscore

    def introduce(self):
        """Prints name and age — will be overridden by Student and Staff"""
        print(f"Hi, I am {self.name} and I am {self.age} years old.")

    def display(self):
        """Prints a simple name and age line"""
        print(f"Name: {self.name} | Age: {self.age}")

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"
