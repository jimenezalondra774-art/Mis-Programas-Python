#imprimir numeros divisibles entre 3 o 5
numero=int(input("Ingrese un numero: "))
if numero % 3 == 0 or numero % 5 == 0:
    print(f"{numero} es divisible entre 3 o 5.")
else:
    print(f"{numero} no es divisible entre 3 o 5.")