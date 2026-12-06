class Dog:
    animal = "Mammal"

    def __init__(self, breed, color):
        self.breed = breed
        self.color = color

dog1 = Dog("Dalmation", "white")
dog2 = Dog("German Shepherd", "golden")

print("Dog 1 Animal Type:", dog1.animal)
print("Dog 1 Color:", dog1.color)
print("Dog 2 Breed:", dog2.breed)
