#Agenda de contactos
agenda = [
    {"nombre": "Ana López", "telefono": "449-123-4567", "email": "ana@email.com"},
    {"nombre": "Carlos Ruiz", "telefono": "449-987-6543", "email": "carlos@email.com"}
]

def agregar_contacto(nombre, telefono, email):
    agenda.append({"nombre": nombre, "telefono": telefono, "email": email})
    print(f"Contacto '{nombre}' agregado correctamente.")

def buscar_contacto(nombre):
    encontrados = [c for c in agenda if nombre.lower() in c["nombre"].lower()]
    if encontrados:
        print("\n--- Resultados de búsqueda ---")
        for c in encontrados:
            print(f"Nombre: {c['nombre']} | Tel: {c['telefono']} | Email: {c['email']}")
    else:
        print(f"No se encontró ningún contacto con '{nombre}'.")

def eliminar_contacto(nombre):
    for c in agenda:
        if c["nombre"].lower() == nombre.lower():
            agenda.remove(c)
            print(f"Contacto '{c['nombre']}' eliminado.")
            return
    print(f"No se encontró el contacto '{nombre}' para eliminar.")

def listar_contactos():
    print("\n--- LISTA DE CONTACTOS ---")
    if not agenda:
        print("La agenda está vacía.")
    for c in agenda:
        print(f"Nombre: {c['nombre']} | Tel: {c['telefono']} | Email: {c['email']}")

# Menú interactivo para probar las funciones
while True:
    print("\n1. Agregar contacto | 2. Buscar | 3. Eliminar | 4. Listar todos | 5. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        nom = input("Nombre: ")
        tel = input("Teléfono: ")
        mail = input("Email: ")
        agregar_contacto(nom, tel, mail)
    elif opcion == "2":
        nom = input("Nombre a buscar: ")
        buscar_contacto(nom)
    elif opcion == "3":
        nom = input("Nombre exacto a eliminar: ")
        eliminar_contacto(nom)
    elif opcion == "4":
        listar_contactos()
    elif opcion == "5":
        break
    else:
        print("Opción no válida.")