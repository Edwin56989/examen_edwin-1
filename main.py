import numpy as np
from clases.areas import Triangulo, Rectangulo

print("=== CÁLCULO DE ÁREAS ===\n")

# Capturar datos del triángulo
print("--- TRIÁNGULO ---")
base_tri = float(input("Ingresa la base del triángulo: "))
altura_tri = float(input("Ingresa la altura del triángulo: "))

# Capturar datos del rectángulo
print("\n--- RECTÁNGULO ---")
base_rect = float(input("Ingresa la base del rectángulo: "))
altura_rect = float(input("Ingresa la altura del rectángulo: "))

# Crear objetos y calcular áreas
triangulo = Triangulo(base_tri, altura_tri)
rectangulo = Rectangulo(base_rect, altura_rect)

# Mostrar resultados
print("\n=== RESULTADOS ===")
print(triangulo)
print(rectangulo)
