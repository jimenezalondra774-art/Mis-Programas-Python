# programa que calcule el precio final de un producto aplicando el descuento 
# correspondiente según el precio original

precio_original = float(input("Ingresa el precio original del producto: "))

if precio_original < 0:
    print("Error: Ingresa un precio válido.")
else:
    if precio_original < 100:
        descuento = 0.10  # 10% de descuento
    elif precio_original < 500:
        descuento = 0.20  # 15% de descuento
    else:
        descuento = 0.25  # 20% de descuento

    precio_final = precio_original - (precio_original * descuento)
    print("El precio final del producto es: $", round(precio_final, 2))