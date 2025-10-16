# Exercise 5
import math

class Circle :
    def __init__(self, radius): 
        self.__radius = radius

    def getRadius(self):
        return self.__radius

    def setRadius(self, newRadius):
        self.__radius = newRadius

    def getArea(self):
        area = math.pi * (self.__radius ** 2)
        return area

    def getCircumference(self):
        circ = 2 * math.pi * self.__radius
        return circ

radius = float(input("Enter the circle's radius: "))
myCircle = Circle(radius)

print(f"Area: {myCircle.getArea():.4f}")
print(f"Circ: {myCircle.getCircumference():.4f}")