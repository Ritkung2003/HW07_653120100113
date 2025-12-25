
class Rectangle:
    def __init__(self, width:float=1.0, height:float=1.0):
        self.__width = width
        self.__height = height

    @property
    def Width(self):
        return self.__width

    @Width.setter
    def Width(self, width:float):
        self.__width = width

    @property
    def Height(self):
        return self.__height
    
    @Height.setter
    def Height(self, height:float):
        self.__height = height

    def area(self):
        return self.__width * self.__height
    
    def rec_info(self):
        return f"Rectangle: Width = {self.__width}, Height = {self.__height}, Area = {self.area():.2f}"