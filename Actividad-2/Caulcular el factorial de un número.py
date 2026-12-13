#Caulcular el factorial de un número
# Solicitar el número al usuario
entrada = input("Ingresa un número entero para calcular su factorial: ")

# Validar que la entrada sea un número entero no negativo
if entrada.isdigit():
    n = int(entrada)
    factorial = 1  # Empezamos en 1 (esto también cubre el caso 0! = 1)

    # Multiplicar los números desde 1 hasta n
    for i in range(1, n + 1):
        factorial = factorial * i

    print(f"El factorial de {n} ({n}!) es: {factorial}")
else:
    print("Entrada inválida. Por favor, ingresa un número entero mayor o igual a 0.")