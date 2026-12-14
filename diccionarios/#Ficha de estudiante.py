#Ficha de estudiante
estudiante = {}

estudiante["nombre"] = input("Ingresa el nombre del estudiante: ")
estudiante["edad"] = int(input("Ingresa la edad: "))
estudiante["carrera"] = input("Ingresa la carrera: ")
estudiante["promedio"] = float(input("Ingresa el promedio: "))

print("\n==============================")
print("      FICHA DE ESTUDIANTE     ")
print("==============================")
print(f"Nombre   : {estudiante['nombre']}")
print(f"Edad     : {estudiante['edad']} años")
print(f"Carrera  : {estudiante['carrera']}")
print(f"Promedio : {estudiante['promedio']:.2f}")
print("==============================")