#programa que convierta una temperatura ingresada en grados Celsius a Fahrenheit o Kelvin
# según la elección del usuario
temperatura = float(input("Ingrese la temperatura en grados Celsius: "))
escala = input("Ingrese la escala a la que desea convertir (Fahrenheit o Kelvin) F/K: ")

if escala == "F":
    temperatura_convertida = (temperatura * 9/5) + 32
    print("La temperatura en Fahrenheit es:", temperatura_convertida)
elif escala == "K":
    temperatura_convertida = temperatura + 273.15
    print("La temperatura en Kelvin es:", temperatura_convertida)
else:
    print("Escala inválida. Por favor, ingrese 'F' o 'K'.")