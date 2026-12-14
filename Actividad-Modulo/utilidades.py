"""Módulo de utilidades para manipulación de fechas y cadenas de texto."""

from datetime import datetime, timedelta
import calendar


def fecha_semana_despues(fecha_str):
    """Recibe una fecha 'YYYY-MM-DD' y devuelve la fecha de una semana después."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    nueva_fecha = fecha + timedelta(weeks=1)
    return nueva_fecha.strftime("%Y-%m-%d")


def fecha_mes_antes(fecha_str):
    """Recibe una fecha 'YYYY-MM-DD' y devuelve la fecha de un mes antes."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    if fecha.month == 1:
        anio = fecha.year - 1
        mes = 12
    else:
        anio = fecha.year
        mes = fecha.month - 1

    ultimo_dia_mes = calendar.monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia_mes)

    nueva_fecha = fecha.replace(year=anio, month=mes, day=dia)
    return nueva_fecha.strftime("%Y-%m-%d")


def comparar_cadenas(cad1, cad2):
    """Devuelve una tupla con (misma_longitud, iguales, iguales_sin_mayusculas)."""
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_sin_mayus = cad1.lower() == cad2.lower()
    return (misma_longitud, son_iguales, iguales_sin_mayus)


def contar_palabra(texto, palabra):
    """Cuenta cuántas veces aparece una palabra en un texto ignorando mayúsculas."""
    palabras_texto = texto.lower().split()
    palabras_limpias = [p.strip(".,;:¡!¿?\"'()") for p in palabras_texto]
    return palabras_limpias.count(palabra.lower())


def nombre_mayusculas(nombre):
    """Convierte un nombre completo a letras mayúsculas."""
    return nombre.upper()