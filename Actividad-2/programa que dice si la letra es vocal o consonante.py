#programa que solicite al usuario ingresar letras y vaya indicando si son vocales
#o consonantes. El programa deberá terminar cuando el usuario ingrese un espacio.

while True:
    letra = input("Ingresa una letra (o un espacio para salir): ")

    if letra == " ":
        print("Programa terminado.")
        break
    elif letra.lower() in "aeiou":
        print(f"La letra '{letra}' es una vocal.")
    elif letra.isalpha():
        print(f"La letra '{letra}' es una consonante.")
    else:
        print("Por favor, ingresa solo letras.")