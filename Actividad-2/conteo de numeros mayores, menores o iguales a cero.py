#conteo de numeros mayores, menores o iguales a 0
entrada=input("ingrese 10 numeros separados por espacio: ")
numeros=entrada.split()
# Revisamos que la cantidad de elementos en la lista sea exactamente 10
if len(numeros) == 10:
    mayores = 0
    menores = 0
    iguales = 0

for n in numeros:
    if int(n) > 0:
        mayores += 1
    elif int(n) < 0:
        menores += 1
    else:
        iguales += 1
print(f"Mayores a 0: {mayores}")
print(f"Menores a 0: {menores}")
print(f"Iguales a 0: {iguales}")