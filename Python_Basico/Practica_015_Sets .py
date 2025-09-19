""" Practica 15: Sets (Conjuntos) en Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Creación básica de un set
print("\n1. CREACIÓN BÁSICA DE SET")

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}  # Un set es una colección desordenada y sin elementos duplicados
print("Set inicial:", set_colores)  # El orden de impresión puede variar
print()

# 2. Añadir elemento con add()
print("2. MÉTODO add()")

set_colores2 = set_colores.copy()  # copy() para no modificar el set original
set_colores2.add("marrón")  # add(valor) añade un elemento (si ya existe, no cambia nada)
print("Después de add('marrón'):", set_colores2)
print()

# 3. Método remove()
print("3. MÉTODO remove()")

set_colores3 = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}
set_colores3.remove("azul")  # remove(valor) elimina el elemento; si no existe, lanza KeyError
print("Después de remove('azul'):", set_colores3)
print()

print("3b. remove() con elemento inexistente → provoca KeyError")
try:
    set_colores3.remove("cian")  # Intentar eliminar un elemento ausente produce KeyError
except KeyError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 4. Método discard()
print("4. MÉTODO discard()")

set_colores4 = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}
set_colores4.discard("cian")  # discard(valor) no lanza error si el elemento no está
print("Después de discard('cian'):", set_colores4)
print()

# 5. Duplicados en sets
print("5. DUPLICADOS AUTOMÁTICOS DESCONTADOS")

set_duplicados = {"rojo", "verde", "azul", "rojo", "blanco", "rojo", "rojo"}  # Los duplicados se eliminan automáticamente
print("Set con duplicados al declarar:", set_duplicados)  # Aparecerá cada valor solo una vez
print()

# 6. Elementos mutables no permitidos
print("6. ELEMENTOS MUTABLES NO PERMITIDOS (ERROR)")

lista_numeros = [10, 20, 30, 40]  # Las listas son mutables → no pueden ser elementos de un set
try:
    set_err = {76, 47, lista_numeros}  # Intento de usar lista como elemento → TypeError
except TypeError as e:
    print("Error capturado:", type(e).__name__, "-", e)

print("Uso de tupla en su lugar (válido):")
tupla_numeros = (10, 20, 30, 40)  # Las tuplas son inmutables y sí pueden ser elementos del set
set_ok = {76, 47, tupla_numeros}
print("Set válido con tupla:", set_ok)
print()

# 7. Longitud del set con len()
print("7. LONGITUD DE UN SET")

set_colores5 = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}
cantidad = len(set_colores5)  # len() devuelve la cantidad de elementos únicos
print(f"El set tiene {cantidad} elementos.")
print()

# También con cadenas
saludo = "Hola"  # len() también funciona con otros tipos iterables, como str
longitud_saludo = len(saludo)
print(f"El texto '{saludo}' tiene {longitud_saludo} caracteres.")
print()

# 8. Valores mínimo y máximo con min() y max()
print("8. MIN Y MAX EN SETS NUMÉRICOS")

set_numeros = {100, 6578, 54, 4, 56, 2}  # Conjuntos numéricos permiten min/max
valor_minimo = min(set_numeros)
valor_maximo = max(set_numeros)
print("Set de números:", set_numeros)
print("Valor mínimo:", valor_minimo)
print("Valor máximo:", valor_maximo)
print()

print("8b. min / max en sets de cadenas (orden alfabético)")
set_colores6 = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}  # Para str, el orden es lexicográfico (alfabético)
print("Set de cadenas:", set_colores6)
print("Color mínimo alfabéticamente:", min(set_colores6))
print("Color máximo alfabéticamente:", max(set_colores6))
print()

# 9. Uso de frozenset (set inmutable)
print("9. FROZENSET (CONJUNTO INMUTABLE)")

numbers_frozen = frozenset([1, 2, 3, 4, 5])  # frozenset es inmutable: no tiene add/remove
print("frozenset inicial:", numbers_frozen)

print("Intentando agregar con add() al frozenset → error")
try:
    numbers_frozen.add(300)
except AttributeError as e:
    print("Error capturado:", type(e).__name__, "-", e)

print("Intentando eliminar con remove() del frozenset → error")
try:
    numbers_frozen.remove(3)    
except AttributeError as e:
    print("Error capturado:", type(e).__name__, "-", e)

print("El frozenset permanece inalterado:", numbers_frozen)
print()

# 10. Conversión entre tipos: lista, tupla, set
print("10. CONVERSIÓN ENTRE TIPOS")

# Se puede convertir entre tipos dependiendo del uso: tupla (inmutable), lista (ordenable/mutable), set (únicos)
lista_colores = ["rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"]
tupla_colores = tuple(lista_colores)  # De lista a tupla (conserva orden, permite duplicados)
set_colores7 = set(lista_colores)      # De lista a set (elimina duplicados, sin orden garantizado)
print("Lista original:", lista_colores)
print("Convertida a tupla:", tupla_colores)
print("Convertida a set:", set_colores7)
print()