#Ordenamiento burbuja descendente
n = int(input("Ingresa la cantidad de elementos: "))
numeros = []

for i in range(n):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

# Método burbuja descendente (de mayor a menor)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if numeros[j] < numeros[j + 1]:
            # Intercambiamos posiciones
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

print("Lista ordenada de forma descendente:", numeros)