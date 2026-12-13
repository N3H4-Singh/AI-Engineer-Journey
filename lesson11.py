# Lesson 11 — Object-Oriented Programming (OOP)
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("My name is:", self.name)
        print("I am", self.age, "years old.")


student1 = Student("Neha", 22)
student2 = Student("Aman", 24)

student1.introduce()
student2.introduce()

class Animal:
    def eat(self):
        print("This animal is eating.")

class Dog(Animal):
    def bark(self):
        print("Woof! Woof!")

dog1 = Dog()
dog1.eat()
dog1.bark()

class Vehicle:
    def start(self):
        print("The vehicle is starting.")
class Car(Vehicle):
    def drive(self):
        print("The car is driving.")
Car1 = Car()
Car1.start()
Car1.drive()

class Dog:
    def sound(self):
        print("Woof! Woof!")
class Cat:
    def sound(Self):
        print("Meow! Meow!")

dog1 = Dog()
cat1 = Cat()
dog1.sound()
cat1.sound()

class AIModel:
    def predict(self):
        print("Make a Prediction")
class Randomforest(AIModel):
    def predit(self):
        print("Random Forest is Predicting")
Randomforest1 = Randomforest()
Randomforest1 = Randomforest()
Randomforest1.predict()
Randomforest1.predit()

class AIModel:
    def __init__(self, name):
        self.name = name
class Randomforest(AIModel):
    def __init__(self, name, trees):
        super().__init__(name)
        self.trees = trees

model1 = Randomforest("Random Forest", 100)
print(model1.name)
print(model1.trees)
