#programa que permita al usuario ingresar números positivos uno por uno. 
#El programa finalizará cuando se ingrese un número negativo y deberá mostrar
#la media de los números positivos ingresados

numero=float(input("Ingrese un número positivo (o un número negativo para finalizar): "))
suma=0
contador=0
while numero >= 0:
    suma += numero
    contador += 1
    numero=float(input("Ingrese un número positivo (o un número negativo para finalizar): "))
if contador > 0:
    media = suma / contador
    print(f"La media de los números positivos ingresados es: {media}")
else:
    print("No se ingresaron números positivos.")