import numpy as np
from clases.areas import Triangulo, Rectangulo, Circulo

print("=== CÁLCULO DE ÁREAS ===\n")

# Capturar datos del triángulo
print("--- TRIÁNGULO ---")
base_tri = float(input("Ingresa la base del triángulo: "))
altura_tri = float(input("Ingresa la altura del triángulo: "))

# Capturar datos del rectángulo
print("\n--- RECTÁNGULO ---")
base_rect = float(input("Ingresa la base del rectángulo: "))
altura_rect = float(input("Ingresa la altura del rectángulo: "))

# Capturar datos del círculo
print("\n--- CÍRCULO ---")
radio_circ = float(input("Ingresa el radio del círculo: "))

# Crear objetos
triangulo = Triangulo(base_tri, altura_tri)
rectangulo = Rectangulo(base_rect, altura_rect)
circulo = Circulo(radio_circ)

# Mostrar resultados
print("\n=== RESULTADOS ===")
print(triangulo)
print(rectangulo)
print(circulo)