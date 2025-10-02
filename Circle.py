import math as mt


class Circle:
    def __init__(self, r):
        self.radius = r
        
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, r):
        if r > 0:
            self._radius = r
        else:
            self._radius = 1
            
            
    def area(self):
        return mt.pi * (self.radius ** 2)
    
    def perimeter(self):
        return 2 * (mt.pi * self.radius)