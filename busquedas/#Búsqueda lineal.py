#Búsqueda lineal
n = int(input("¿Cuántos números tendrá la lista?: "))
numeros = []

for i in range(n):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

buscar = int(input("Ingresa el número a buscar: "))
encontrado = False

# Búsqueda lineal (revisa uno por uno de izquierda a derecha)
for i in range(len(numeros)):
    if numeros[i] == buscar:
        print(f"El número {buscar} se encuentra en la posición (índice) {i}.")
        encontrado = True
        break

if not encontrado:
    print(f"El número {buscar} no está en la lista.")