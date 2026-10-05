"""
Programa que calcula el Índice de Masa Corporal (IMC)
solicitando el peso en kilogramos y la altura en metros.
"""

def calcular_imc():
    # Entrada de datos
    peso = float(input("Ingresa tu peso en kilogramos (ej. 70.5): "))
    altura = float(input("Ingresa tu altura en metros (ej. 1.75): "))
    
    # Proceso
    imc = peso / (altura * altura)
    
    # Salida
    print(f"\nTu Índice de Masa Corporal (IMC) es: {imc:.2f}")

if __name__ == "__main__":
    calcular_imc()
