"""Programa principal que importa el módulo utilidades y ejecuta un menú repetitivo."""

import utilidades

while True:
    print("\n====================================================")
    print("  MENÚ DE UTILIDADES (Escribe 'salir' para terminar)")
    print("====================================================")

    fecha = input("Ingresa una fecha (YYYY-MM-DD) o 'salir': ").strip()
    if fecha.lower() == "salir":
        print("Programa finalizado.")
        break

    cad1 = input("Ingresa la primera cadena: ")
    if cad1.lower() == "salir":
        print("Programa finalizado.")
        break

    cad2 = input("Ingresa la segunda cadena: ")
    if cad2.lower() == "salir":
        print("Programa finalizado.")
        break

    texto = input("Ingresa un texto: ")
    if texto.lower() == "salir":
        print("Programa finalizado.")
        break

    palabra = input("Ingresa la palabra a contar en el texto: ")
    if palabra.lower() == "salir":
        print("Programa finalizado.")
        break

    nombre = input("Ingresa un nombre completo: ")
    if nombre.lower() == "salir":
        print("Programa finalizado.")
        break

    semana_despues = utilidades.fecha_semana_despues(fecha)
    mes_antes = utilidades.fecha_mes_antes(fecha)
    misma_len, iguales, iguales_sin_mayus = utilidades.comparar_cadenas(cad1, cad2)
    veces_palabra = utilidades.contar_palabra(texto, palabra)
    nombre_mayus = utilidades.nombre_mayusculas(nombre)

    print("\n--- RESULTADOS ---")
    print(f"• Fecha ingresada       : {fecha}")
    print(f"• Una semana después    : {semana_despues}")
    print(f"• Un mes antes          : {mes_antes}")
    print(f"• Comparación cadenas   : Misma longitud={misma_len}, Iguales={iguales}, Sin mayúsculas={iguales_sin_mayus}")
    print(f"• Conteo de '{palabra}' : Aparece {veces_palabra} vez/veces")
    print(f"• Nombre en mayúsculas  : {nombre_mayus}")