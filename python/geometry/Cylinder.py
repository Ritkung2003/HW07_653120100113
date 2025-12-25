import math

class Cylinder:
    def __init__(self, radius:float=1.0, length:float=1.0):
        self.__radius = radius
        self.__length = length
    
    @property
    def Radius(self):
        return self.__radius
    
    @Radius.setter
    def Radius(self, radius:float):
        self.__radius = radius

    @property
    def Length(self):
        return self.__length
    
    @Length.setter
    def Length(self, length:float):
        self.__length = length

    def area(self):
        return 2 * math.pi * self.__radius * (self.__radius + self.__length)
    
    def volume(self):
        return self.area() * self.__length

    def cylinder_info(self):
        return f"Cylinder: Radius = {self.__radius}, Length = {self.__length}, Area = {self.area():.2f}, Volume = {self.volume():.2f}"