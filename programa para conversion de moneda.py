#programa que convierta una cantidad en pesos mexicanos
# a diferentes monedas utilizando una estructura MATCH-CASE

TASA_DOLAR = 19.78
TASA_EURO = 21.40
TASA_BATH = 0.58
TASA_YEN = 0.12
TASA_WON = 0.014
TASA_AUD = 13.00
TASA_SOL = 5.40
TASA_CAD = 14.10
TASA_VES = 0.50
TASA_ARS = 0.020

cantidad_pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))

print("\n--- Opciones de conversión ---")
print("1. Dolar (USD)")
print("2. Euro (EUR)")
print("3. Bath (THB)")
print("4. Yen (JPY)")
print("5. Won (KRW)")
print("6. Dólar Australiano (AUD)")
print("7. Sol (PEN)")
print("8. Dólar Canadiense (CAD)")
print("9. Bolívar (VES)")
print("10. Peso Argentino (ARS)")

moneda = input("Ingrese la moneda a la que desea convertir: ")

match moneda:
    case "Dolar":
        resultado = cantidad_pesos / TASA_DOLAR
        print("La cantidad en dólares es:", resultado)
    case "Euro":
        resultado = cantidad_pesos / TASA_EURO
        print("La cantidad en euros es:", resultado)
    case "Bath":
        resultado = cantidad_pesos / TASA_BATH
        print("La cantidad en bahts es:", resultado)
    case "Yen":
        resultado = cantidad_pesos / TASA_YEN
        print("La cantidad en yenes es:", resultado)
    case "Won":
        resultado = cantidad_pesos / TASA_WON
        print("La cantidad en wons es:", resultado)
    case "AUD":
        resultado = cantidad_pesos / TASA_AUD
        print("La cantidad en dólares australianos es:", resultado)
    case "Sol":
        resultado = cantidad_pesos / TASA_SOL
        print("La cantidad en soles es:", resultado)
    case "CAD":
        resultado = cantidad_pesos / TASA_CAD
        print("La cantidad en dólares canadienses es:", resultado)
    case "VES":
        resultado = cantidad_pesos / TASA_VES
        print("La cantidad en bolívares es:", resultado)
    case "ARS":
        resultado = cantidad_pesos / TASA_ARS
        print("La cantidad en pesos argentinos es:", resultado)
    case _:
        print("Moneda inválida. Por favor, ingrese una moneda válida.")