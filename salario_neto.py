"""
Programa que calcula el salario neto de un empleado 
restando los impuestos y deducciones adicionales.
"""

def calcular_salario():
    # Entrada de datos
    salario_bruto = float(input("Ingresa el salario bruto mensual: $"))
    porcentaje_impuestos = float(input("Ingresa el porcentaje de impuestos (ej. 16): "))
    deducciones = float(input("Ingresa el total de deducciones adicionales: $"))
    
    # Proceso
    impuesto = salario_bruto * (porcentaje_impuestos / 100)
    salario_neto = salario_bruto - impuesto - deducciones
    
    # Salida
    print(f"\n--- Desglose de Salario ---")
    print(f"Salario Bruto: ${salario_bruto:.2f}")
    print(f"Impuestos Retenidos: ${impuesto:.2f}")
    print(f"Deducciones: ${deducciones:.2f}")
    print(f"---------------------------")
    print(f"Salario Neto a recibir: ${salario_neto:.2f}")

if __name__ == "__main__":
    calcular_salario()
