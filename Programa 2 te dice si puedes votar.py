#programa que determina si una persona es elegible para votar
#la edad minima para votar es de 18 años

edad = int(input("Que edad tienes? "))
if edad < 0 or edad > 120:
    print("Edad inválida")
elif edad < 18:
    print("Eres menor de edad, no puedes votar")
else:
    print("Eres mayor de edad, puedes votar")

