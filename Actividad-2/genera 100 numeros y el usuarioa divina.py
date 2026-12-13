#Programa que genera numeros aleatorios del 1 al 100 y el usuario tiene que adivinarlo
import random

numero_secreto = random.randint(1, 100)
intentos = 0

while True:
    intento = int(input("Adivina el numero (entre 1 y 100): "))
    intentos += 1

    if intento == numero_secreto:
        print(f"¡Correcto! Adivinaste el numero en {intentos} intentos.")
        break
    elif intento < numero_secreto:
        print("El numero es mayor.")
    else:
        print("El numero es menor.")