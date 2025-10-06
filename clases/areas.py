import numpy as np
 import math  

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


class Circulo:
    def __init__(self, radio):
        self.radio = np.float64(radio)
    
    def calcular_area(self):
        return math.pi * (self.radio ** 2)
    
    def calcular_circunferencia(self):
        return 2 * math.pi * self.radio 
    
    def __str__(self):
        return f"Círculo: radio={self.radio}, área={self.calcular_area():.2f}, circunferencia={self.calcular_circunferencia():.2f}"