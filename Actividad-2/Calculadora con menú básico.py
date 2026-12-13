#Calculadora básica con menú para suma, resta multiplicación y división
while True:
    opcion=input("Selecciona una opción:\n1. Suma\n2. Resta\n3. Multiplicación\n4. División\n5. Salir\n")
    if opcion=="5":
        print("Saliendo del programa...")
        break
    num1=float(input("Ingresa el primer número: "))
    num2=float(input("Ingresa el segundo número: "))
    if opcion=="1":
        resultado=num1+num2
        print(f"El resultado de la suma es: {resultado}")
    elif opcion=="2":
        resultado=num1-num2
        print(f"El resultado de la resta es: {resultado}")
    elif opcion=="3":
        resultado=num1*num2
        print(f"El resultado de la multiplicación es: {resultado}")
    elif opcion=="4":
        if num2 != 0:
            resultado=num1/num2
            print(f"El resultado de la división es: {resultado}")
        else:
            print("Error: No se puede dividir entre cero.")