#programa que determine la estación del año a partir de un número de mes
# ingresado por el usuario

mes = int(input("Ingrese un número de mes (1-12): "))

match mes:
    case 12 | 1 | 2:
        print("La estación del año es: Invierno")
    case 3 | 4 | 5:
        print("La estación del año es: Primavera")
    case 6 | 7 | 8:
        print("La estación del año es: Verano")
    case 9 | 10 | 11:
        print("La estación del año es: Otoño")
    case _:
        print("Número de mes inválido. Por favor, ingresa un número entre 1 y 12.")