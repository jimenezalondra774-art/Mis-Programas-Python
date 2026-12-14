#Transpuesta de una matriz (bidimensional 3×3)
matriz = []
transpuesta = []

print("--- Ingresa los valores de la Matriz (3x3) ---")
for i in range(3):
    fila = []
    for j in range(3):
        val = int(input(f"Elemento [{i}][{j}]: "))
        fila.append(val)
    matriz.append(fila)

# Calcular la transpuesta (intercambiar filas por columnas)
for j in range(3):
    nueva_fila = []
    for i in range(3):
        nueva_fila.append(matriz[i][j])
    transpuesta.append(nueva_fila)

print("\nMatriz original:")
for fila in matriz:
    print(fila)

print("\nMatriz transpuesta:")
for fila in transpuesta:
    print(fila)