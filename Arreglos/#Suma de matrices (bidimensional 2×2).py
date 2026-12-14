#Suma de matrices (bidimensional 2×2)
matriz_a = []
matriz_b = []
matriz_suma = []

print("--- Ingresa los valores de la Matriz A (2x2) ---")
for i in range(2):
    fila = []
    for j in range(2):
        val = int(input(f"A[{i}][{j}]: "))
        fila.append(val)
    matriz_a.append(fila)

print("\n--- Ingresa los valores de la Matriz B (2x2) ---")
for i in range(2):
    fila = []
    for j in range(2):
        val = int(input(f"B[{i}][{j}]: "))
        fila.append(val)
    matriz_b.append(fila)

# Sumar ambas matrices
for i in range(2):
    fila_suma = []
    for j in range(2):
        fila_suma.append(matriz_a[i][j] + matriz_b[i][j])
    matriz_suma.append(fila_suma)

print("\nMatriz resultante (A + B):")
for fila in matriz_suma:
    print(fila)