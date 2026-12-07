# Calcula la calificacion final de una materia, tomando en cuenta las calificaciones
#parciales, de examen y proyecto con un valor de 40, 30 y 30 % respectivamente
parcial = float(input("Cual es tu calificacion de parciales? "))
if 0<= parcial <= 100:
    print("Tu calificacion es válida ", parcial)
else:
    print("Tu calificacion debe estar entre 0 y 100 ")
proyecto = float(input("Cual es la calificacion de u proyecto? "))
if 0<= proyecto <= 100:
    print("Tu calificacion es válida ", proyecto)
else:
    print("Tu calificacion debe estar entre 0 y 100 ")
examen = float(input("Cual es la calificacion de tu examen final? "))
if 0<= examen <= 100:
    print("Tu calificacion es válida ", examen)
else:
    print("Tu calificacion debe estar entre 0 y 100 ")  

    # Verificamos que las 3 sean válidas antes de calcular
if (0 <= parcial <= 100) and (0 <= proyecto <= 100) and (0 <= examen <= 100):
    calificacion_final = (parcial * 0.40) + (proyecto * 0.30) + (examen * 0.30)
    print("Tu calificación final es:", calificacion_final)
else:
    print("No se puede calcular la calificación final porque hay datos inválidos.")
