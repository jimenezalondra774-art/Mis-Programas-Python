#Encontrar número mayor y menor
numeros = []

for i in range(8):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

mayor = max(numeros)
menor = min(numeros)

print(f"Lista ingresada: {numeros}")
print(f"El número mayor es: {mayor}")
print(f"El número menor es: {menor}")