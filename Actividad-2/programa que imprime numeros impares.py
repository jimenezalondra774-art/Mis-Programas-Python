#Desarrolla un programa que solicite al usuario un número entero 
#positivo y muestre todos los números impares desde 1 hasta ese número.
#Utiliza un bucle do-while simulado.

# 1. Validación de entrada
while True:
    numero = int(input("Ingresa un número entero positivo: "))
    if numero > 0:
        break
    else:
        print("Por favor, ingresa un número entero positivo.")

# 2. Bucle do-while simulado para mostrar los impares
contador = 1
while True:
    if contador % 2 != 0:
        print(contador)
    
    contador += 1  # Aumentamos el contador en cada vuelta
    
    if contador > numero:  # Condición de salida de la pista
        break