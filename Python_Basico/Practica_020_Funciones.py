""" Practica 20: Funciones en Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. DEFINICIÓN BÁSICA DE UNA FUNCIÓN
print("\n1. DEFINICIÓN Y USO BÁSICO")

def saludar():
    print("Hola desde una función")

saludar()  # Llamada correcta
print()

# Intento de pasar argumento a función sin parámetros
print("1b. ERROR AL PASAR ARGUMENTOS EXTRA")
try:
    saludar("Alan")  # Esto da error porque la función no acepta parámetros
except TypeError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 2. FUNCIONES CON PARÁMETROS
print("2. FUNCIONES CON PARÁMETROS")

def saludar_persona(nombre):
    print("Hola", nombre)

saludar_persona("Alan")
saludar_persona("María")
print()

# 3. FUNCIONES CON RETORNO
print("3. FUNCIONES CON RETORNO")

def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print("La suma de 5 + 3 es:", resultado)

# Error: faltan argumentos
print("3b. ERROR AL OMITIR ARGUMENTOS")
try:
    sumar(10)  # Solo se pasa un argumento en vez de 2
except TypeError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 4. PARÁMETROS CON VALORES POR DEFECTO
print("4. PARÁMETROS CON VALORES POR DEFECTO")

def presentar(nombre, edad=18):
    print("Nombre:", nombre, "| Edad:", edad)

presentar("Alan", 22)
presentar("Lucía")  # Usa 18 como valor por defecto
print()

# 5. FUNCIONES CON MÚLTIPLES RETORNOS
print("5. MÚLTIPLES RETORNOS")

def operaciones(a, b):
    suma = a + b
    resta = a - b
    return suma, resta  # Devuelve una tupla

resultado = operaciones(10, 4)
print("Suma y resta de 10 y 4:", resultado)
print()

# 6. FUNCIONES ANIDADAS
print("6. FUNCIONES ANIDADAS")

def funcion_externa(x):
    def funcion_interna(y):
        return y * 2
    return funcion_interna(x) + 3

print("Resultado función anidada con x=5:", funcion_externa(5))
print()

# 7. FUNCIONES LAMBDA (anónimas)
print("7. FUNCIONES LAMBDA")

doble = lambda x: x * 2
print("El doble de 7 es:", doble(7))

multiplicar = lambda a, b: a * b
print("5 x 4 =", multiplicar(5, 4))
print()

# Error: usar lambda sin suficientes argumentos
print("7b. ERROR CON LAMBDA")
try:
    print(doble())  # No se pasó el argumento requerido
except TypeError as e:
    print("Error capturado:", type(e).__name__, "-", e)
