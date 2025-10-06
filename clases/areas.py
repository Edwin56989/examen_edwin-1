import numpy as np

class Triangulo:
    def __init__(self, base, altura):
        self.base = np.float64(base)
        self.altura = np.float64(altura)
    
    def calcular_area(self):
        return (self.base * self.altura) / 2
    
    def __str__(self):
        return f"Triángulo: base={self.base}, altura={self.altura}, área={self.calcular_area()}"


class Rectangulo:
    def __init__(self, base, altura):
        self.base = np.float64(base)
        self.altura = np.float64(altura)
    
    def calcular_area(self):
        return self.base * self.altura
    
    def __str__(self):
        return f"Rectángulo: base={self.base}, altura={self.altura}, área={self.calcular_area()}"