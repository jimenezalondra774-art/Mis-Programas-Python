#Generar secuencia de cuadrados (con o-while simulado)
# 1. Pedimos y validamos que el número sea entero positivo
while True:
    numero = int(input("Ingresa un número entero positivo: "))
    if numero > 0:
        break
    else:
        print("Por favor, ingresa un número entero positivo.")

# 2. Bucle do-while simulado para mostrar los cuadrados
i = 1
while True:
    print(f"El cuadrado de {i} es: {i ** 2}")
    
    i += 1
    
    if i > numero:
        break