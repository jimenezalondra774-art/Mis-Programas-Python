"""
Programa para calcular el área de un rectángulo a partir
de la base y la altura proporcionadas por el usuario.
"""

def calcular_area():
    # Entrada de datos
    base = float(input("Ingresa la base del rectángulo: "))
    altura = float(input("Ingresa la altura del rectángulo: "))
    
    # Proceso
    area = base * altura
    
    # Salida
    print(f"\nEl área del rectángulo es: {area:.2f}")

if __name__ == "__main__":
    calcular_area()
