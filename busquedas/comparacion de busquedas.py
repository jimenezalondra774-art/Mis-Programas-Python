#Comparación de búsquedas (1000 números aleatorios)
import random

# Generamos 1000 números aleatorios entre 1 y 5000 y los ordenamos
numeros = [random.randint(1, 5000) for _ in range(1000)]
numeros.sort()

print("Primeros 10 números de la lista generada:", numeros[:10])
buscar = int(input("Ingresa el número a buscar (entre 1 y 5000): "))

# --- 1. Búsqueda lineal ---
comparaciones_lineal = 0
encontrado_lineal = -1

for i in range(len(numeros)):
    comparaciones_lineal += 1
    if numeros[i] == buscar:
        encontrado_lineal = i
        break

# --- 2. Búsqueda binaria ---
comparaciones_binaria = 0
encontrado_binaria = -1
izquierda = 0
derecha = len(numeros) - 1

while izquierda <= derecha:
    comparaciones_binaria += 1
    medio = (izquierda + derecha) // 2
    
    if numeros[medio] == buscar:
        encontrado_binaria = medio
        break
    elif numeros[medio] < buscar:
        izquierda = medio + 1
    else:
        derecha = medio - 1

# --- Resultados ---
print("\n--- RESULTADOS ---")
if encontrado_lineal != -1:
    print(f"Número encontrado en el índice {encontrado_lineal}.")
else:
    print("El número no se encontró en la lista.")

print(f"Comparaciones en búsqueda lineal: {comparaciones_lineal}")
print(f"Comparaciones en búsqueda binaria: {comparaciones_binaria}")

# Explicación de eficiencia:
# La búsqueda binaria es mucho más eficiente porque aprovecha que la lista
# ya está ordenada para dividir el espacio de búsqueda a la mitad en cada paso
# (complejidad O(log n)), descartando cientos de elementos de golpe. En cambio,
# la búsqueda lineal revisa elemento por elemento desde el inicio (complejidad O(n)),
# pudiendo requerir hasta 1000 comparaciones en el peor de los casos frente a un
# máximo de ~10 comparaciones en la búsqueda binaria.