""" Practica 16: Diccionarios en Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Creación de diccionario básico
print("\n1. CREACIÓN DE DICCIONARIO BÁSICO")

camiseta = {
    "color": "rojo",       # Clave "color", valor "rojo"
    "talla": "L",          # Clave "talla", valor "L"
    "precio": 100,         # Clave "precio", valor numérico
    "unidades": 10         # Clave "unidades", número de unidades en stock
}
print("Diccionario camiseta:", camiseta)
print()

# 2. Obtener valor a partir de clave existente
print("2. OBTENER VALOR POR CLAVE EXISTENTE")

dato_color = camiseta["color"]  # Acceso mediante clave
print("El color de la camiseta es:", dato_color)
print()

# 3. Error por clave inexistente
print("3. ERROR POR CLAVE INEXISTENTE")

try:
    print(camiseta["material"])  # Clave que no existe → KeyError
except KeyError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 4. Reasignar valor existente
print("4. REASIGNAR VALOR DE CLAVE EXISTENTE")

print(f"Unidades antes: {camiseta['unidades']}")
camiseta["unidades"] = 25  # Reasignación
print(f"Unidades después: {camiseta['unidades']}")
print()

# 5. Crear clave nueva con valor
print("5. CREAR NUEVA CLAVE-VALOR")

camiseta["material"] = "100% Algodón"  # Añadir nuevo par
print("Diccionario tras añadir 'material':", camiseta)
print()

# 6. Eliminar clave-valor específico
print("6. ELIMINAR CLAVE Y VALOR")

del camiseta["color"]  # Elimina la clave "color" y su valor
print("Diccionario después de eliminar 'color':", camiseta)
print()

# 7. Eliminar diccionario entero
print("7. ELIMINAR EL DICCIONARIO COMPLETO")

del camiseta  # Se elimina la referencia al objeto
try:
    print(camiseta)  # Esto provocará NameError
except NameError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()
