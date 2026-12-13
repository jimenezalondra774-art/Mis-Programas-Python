#cuenta cuanatas veces aparece la letra a en una palabra
palabra = input("Ingresa una palabra: ")
contador = 0
for letra in palabra:
    if letra.lower() == "a":  # Convierte "A" en "a" solo para revisarla
        contador += 1
print(f"La letra 'a' aparece {contador} veces en la palabra '{palabra}'.")