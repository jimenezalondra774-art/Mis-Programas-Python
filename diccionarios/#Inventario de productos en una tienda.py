#Inventario de productos en una tienda
inventario = {
    "P001": {"nombre": "Laptop", "precio": 15000.0, "stock": 3},
    "P002": {"nombre": "Mouse inalámbrico", "precio": 350.0, "stock": 12},
    "P003": {"nombre": "Teclado mecánico", "precio": 1200.0, "stock": 4},
    "P004": {"nombre": "Monitor 24 pulgadas", "precio": 4200.0, "stock": 7},
    "P005": {"nombre": "Cable HDMI", "precio": 150.0, "stock": 2}
}

# 1. Valor total del inventario (precio * stock de cada producto)
valor_total = sum(datos["precio"] * datos["stock"] for datos in inventario.values())

# 2. Producto más caro y más barato
mas_caro = max(inventario.values(), key=lambda x: x["precio"])
mas_barato = min(inventario.values(), key=lambda x: x["precio"])

# 3. Productos con stock bajo (menos de 5 unidades)
stock_bajo = {codigo: datos for codigo, datos in inventario.items() if datos["stock"] < 5}

print("--- REPORTE DE INVENTARIO ---")
print(f"Valor total del inventario: ${valor_total:,.2f}")
print(f"Producto más caro: {mas_caro['nombre']} (${mas_caro['precio']:,.2f})")
print(f"Producto más barato: {mas_barato['nombre']} (${mas_barato['precio']:,.2f})")

print("\nProductos con stock bajo (< 5 unidades):")
for codigo, datos in stock_bajo.items():
    print(f"- [{codigo}] {datos['nombre']}: {datos['stock']} unidades")