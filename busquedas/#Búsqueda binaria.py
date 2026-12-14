#Búsqueda binaria
n = int(input("¿Cuántos números tendrá la lista?: "))
numeros = []

for i in range(n):
    num = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

# La búsqueda binaria requiere que la lista esté ordenada
numeros.sort()
print("Lista ordenada:", numeros)

buscar = int(input("Ingresa el número a buscar: "))

izquierda = 0
derecha = len(numeros) - 1
encontrado = False

while izquierda <= derecha:
    medio = (izquierda + derecha) // 2
    
    if numeros[medio] == buscar:
        print(f"El número {buscar} se encuentra en la posición (índice) {medio}.")
        encontrado = True
        break
    elif numeros[medio] < buscar:
        izquierda = medio + 1  # Descartamos la mitad izquierda
    else:
        derecha = medio - 1    # Descartamos la mitad derecha

if not encontrado:
    print(f"El número {buscar} no está en la lista.")