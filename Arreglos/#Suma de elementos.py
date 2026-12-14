#Suma de elementos
numeros = []

for i in range(5):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

suma_total = sum(numeros)

print(f"Lista ingresada: {numeros}")
print(f"La suma total de los elementos es: {suma_total}")