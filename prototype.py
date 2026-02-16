import copy 
from abc import ABC, abstractmethod



class shape(ABC):
    @abstractmethod
    def draw(self):
        pass

class Square(shape):
    def __init__(self,size):
        self.size = size
    
    def draw(self):
        print(f"Drawing a square of size{self.size}")

class Circle(shape):
    def __init__(self, radius):
        self.radius = radius
    
    def draw(self):
        print(f"Drawing a circlr of radisu{self.radius}")

class AbstarctArt:
    def __init__(self, bg_color, shapes):
        self.bg_color = bg_color
        self.shapes = shapes 

    def draw(self):
        print(f"Bckground color is {self.bg_color}")
        [x.draw() for x in shapes ]

if __name__ == "__main__":
    shapes = [Square(5), Square(3), Circle(8)]
    art1 =AbstarctArt("red", shape)


    art2 = copy.copy(art1)
    art1.draw()
    art2.draw()

         


    