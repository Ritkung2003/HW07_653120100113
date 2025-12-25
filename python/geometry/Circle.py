import math

class Circle:
    def __init__(self, radius:float=1.0):
        self.__radius = radius

    @property
    def Radius(self):
        return self.__radius
    
    @Radius.setter
    def Radius(self, radius:float):
        self.__radius = radius

    def area(self):
        return math.pi * pow(self.__radius, 2)

    def cir_info(self):
        return f"Circle: Radius = {self.__radius}, Area = {self.area():.2f}"