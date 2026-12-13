#Generar una secuencia aritmética (con do-while simulado)

primer_numero = int(input("Ingresa el primer número: "))
diferencia = int(input("Ingresa la diferencia: "))
maximo = int(input("Ingresa el número máximo: "))

for n in range(primer_numero, maximo + 1, diferencia):
    print(n)