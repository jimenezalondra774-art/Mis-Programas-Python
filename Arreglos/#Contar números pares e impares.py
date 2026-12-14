#Contar números pares e impares
numeros = []
pares = 0
impares = 0

for i in range(10):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

for num in numeros:
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Lista ingresada: {numeros}")
print(f"Cantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")