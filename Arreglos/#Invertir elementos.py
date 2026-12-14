#Invertir elementos
numeros = []

for i in range(6):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

print(f"Lista original: {numeros}")

numeros.reverse()
print(f"Lista invertida: {numeros}")