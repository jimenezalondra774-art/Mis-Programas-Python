#programa que reciba una calificación numérica y asigne una letra

calificacion = float(input("Ingresa tu calificación numérica (0 a 100): "))

if calificacion < 0 or calificacion > 100:
    print("Error: Ingresa una calificación válida entre 0 y 100.")
elif calificacion >= 90:
    print("Tu calificación en letra es: A")
elif calificacion >= 80:
    print("Tu calificación en letra es: B")
elif calificacion >= 70:
    print("Tu calificación en letra es: C")
elif calificacion >= 60:
    print("Tu calificación en letra es: D")
else:
    print("Tu calificación en letra es: F")