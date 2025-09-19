""" Practica 19: Condicionales y Bucles en Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. EJEMPLO: if simple
print("\n1. IF SIMPLE")

# Se evalúa una condición; si se cumple (True), se ejecuta el bloque indentado
edad = 25
if edad >= 18:
    print("Es mayor de edad.")
print()

# 2. EJEMPLO: if-else
print("2. IF-ELSE")

# Rama alternativa: si no se cumple la condición del if, se ejecuta el else
edad = 16
if edad >= 18:
    print("Es mayor de edad.")
else:
    print("Es menor de edad.")
print()

# 3. EJEMPLO: fallo de lógica (varios if independientes)
print("3. FALLO DE LÓGICA (Varios IF independientes)")

edad = 76

# Mal diseño: usar varios if independientes puede imprimir varias categorías a la vez
if edad < 18:
    print("Es menor de edad.")
if edad >= 18:
    print("Es adulto.")
if edad > 65:
    print("Es maduro.")
if edad > 75:
    print("Es anciano.")
print()

# 4. CORRECCIÓN con operadores lógicos (and)
print("4. CORRECCIÓN CON AND (rangos exclusivos)")

edad = 76
# Corrección parcial: cada rango se acota usando and para evitar solapes
if edad < 18:
    print("Es menor de edad.")
if edad >= 18 and edad <= 65:
    print("Es adulto.")
if edad > 65 and edad <= 75:
    print("Es maduro.")
if edad > 75:
    print("Es anciano.")
print()

# 5. if-elif-else con rangos (estructura recomendada)
print("5. IF-ELIF-ELSE (rangos claros)")

edad = 32  # prueba cambiando este valor
# Estructura recomendada: solo una rama puede ejecutarse (mutuamente excluyentes)
if edad >= 1 and edad < 18:
    print("Es menor de edad.")
elif edad >= 18 and edad < 65:
    print("Es adulto.")
elif edad >= 65 and edad < 75:
    print("Es maduro.")
elif edad >= 75 and edad < 110:
    print("Es anciano.")
else:
    print("¡No creo que tengas esa edad!")
print()

# 6. Condicional con type()
print("6. CONDICIONAL CON type()")

# Ejemplo 1: comprobación directa (asignar manualmente)
valor = 10.5  # prueba también con 10, "hola", True, (1,2), [1,2], {1,2}, {"a":1}
# Comparación exacta del tipo con 'is' (útil cuando no se desean subclases)
if type(valor) is float:
    print("La variable contiene un número decimal.")
elif type(valor) is int:
    print("La variable contiene un número entero.")
elif type(valor) is str:
    print("La variable contiene una cadena.")
elif type(valor) is bool:
    print("La variable contiene un booleano.")
elif type(valor) is tuple:
    print("La variable contiene una tupla.")
elif type(valor) is list:
    print("La variable contiene una lista.")
elif type(valor) is set:
    print("La variable contiene un set.")
elif type(valor) is dict:
    print("La variable contiene un diccionario.")
else:
    print("Tipo de dato no contemplado.")
print()

# 7. Optimización: guardar tipo en variable 'tipo'
print("7. GUARDANDO type() EN 'tipo'")

valor = (1, 2, 3)  # prueba con diferentes tipos
tipo = type(valor)
# Micro-optimización: guarda el resultado de type() para no llamarlo varias veces
if tipo is float:
    print("La variable contiene un número decimal.")
elif tipo is int:
    print("La variable contiene un número entero.")
elif tipo is str:
    print("La variable contiene una cadena.")
elif tipo is tuple:
    print("La variable contiene una tupla.")
elif tipo is list:
    print("La variable contiene una lista.")
elif tipo is set:
    print("La variable contiene un set.")
elif tipo is dict:
    print("La variable contiene un diccionario.")
else:
    print("Valor no contemplado.")
print()

# 8. Combinación is not
print("8. COMBINACIÓN 'is not'")
valor = 10
# Correcto: compara el tipo de 'valor'; 'valor is not float' siempre será True
if type(valor) is not float:
    print("No es un decimal.")
else:
    print("Es un decimal.")
print()

# 9. Operador ternario
print("9. OPERADOR TERNARIO")
# (Ejemplo interactivo) Sintaxis: A if condición else B
try:
    edad_input = int(input("Introduzca su edad (para ejemplo ternario): "))
    resultado = "Es usted mayor de edad" if edad_input >= 18 else "Es usted menor de edad"
    print(resultado)
except Exception:
    print("Entrada no válida para el ejemplo ternario (se esperaba entero).")
print()

# 10. El condicional match (ejemplo HTTP con strings)
print("10. CONDICIONAL match (ejemplo con códigos HTTP como str)")
# match evalúa patrones; aquí usamos strings como códigos HTTP
codigo = input("Introduzca un código HTTP (ej. '200', '404'): ")
match codigo:
    case "200":
        print("Todo ok.")
    case "301":
        print("Movimiento permanente de la página.")
    case "302":
        print("Movimiento temporal de la página.")
    case "404":
        print("Página no encontrada.")
    case "500":
        print("Error interno del servidor.")
    case "503":
        print("Servicio no disponible.")
    case _:
        print("Código no disponible.")
print()

# 11. match con int y patrones numéricos (agrupación por categorías)
print("11. match con int y patrones agrupados")
# Agrupar varios valores con | permite mapear categorías
try:
    codigo_num = int(input("Introduzca un código HTTP (número, ej. 200): "))
    match codigo_num:
        case 100 | 101 | 102:
            print("Código de tipo informativo.")
        case 200 | 201 | 202 | 203:
            print("Código de éxito")
        case 300 | 301 | 302 | 303:
            print("Código de redirección.")
        case 400 | 404 | 407:
            print("Código de error en el cliente.")
        case 500 | 502 | 599:
            print("Código de error en el servidor.")
        case _:
            print("Código no disponible.")
except ValueError:
    print("Entrada no numérica; salto de ejemplo agrupado.")
print()

# 12. match: mezcla de patrones simples y agrupados
print("12. match: mezcla de patrones simples y agrupados")
# Mezcla de casos simples y grupos con | en un mismo match
try:
    codigo_num2 = int(input("Introduzca un código HTTP para mezcla de patterns (ej. 100, 200): "))
    match codigo_num2:
        case 100:
            print("Continuar.")
        case 101:
            print("Cambiando de protocolos.")
        case 102:
            print("Procesando.")
        case 200 | 201 | 202 | 203:
            print("Código de éxito.")
        case 300 | 301 | 302 | 303:
            print("Código de redirección.")
        case 400 | 404 | 407:
            print("Código de error en el cliente.")
        case 500 | 502 | 599:
            print("Código de error en el servidor.")
        case _:
            print("Código no disponible.")
except ValueError:
    print("Entrada no válida para este ejemplo (se esperaba entero).")
print()

# 13. match con estructuras de datos (lista)
print("13. match con estructuras de datos (lista)")
lista_numeros = [10, 20, 30]
match lista_numeros:
    case [102, 48]:
        print("Bloque n.º 1.")
    case [10, 20, 30]:
        print("Bloque n.º 2.")
    case _:
        print("Ninguna coincidencia.")
print()

# 14. FOR básico con range()
print("14. BUCLE for con range()")
for i in range(5):
    print(f"El valor del bucle es: {i}.")
print()

# 15. Sintaxis y parámetros de range()
print("15. SINTAXIS range() (ejemplos)")
print("range(5) -->", range(5))
print("list(range(5)) -->", list(range(5)))
print()

# range(start, stop): comienza en 'start' y llega hasta 'stop' sin incluirlo
print("Ejemplo range(start, stop):")
for i in range(3, 7):
    print(f"El valor del bucle es: {i}.")
print()

# range(start, stop, step): avanza con saltos de 'step'
print("Ejemplo range(start, stop, step):")
for i in range(3, 12, 4):
    print(f"El valor del bucle es: {i}.")
print()

# Con paso negativo se recorre hacia atrás
print("Ejemplo range con paso negativo (decremento):")
for i in range(3, -12, -4):
    print(f"El valor del bucle es: {i}.")
print()

# Si start > stop y step positivo, la secuencia es vacía
print("Ejemplo secuencia vacía (range(10,0)) -> lista:", list(range(10, 0)))
print()

# 16. Operador 'in' en cadenas y listas
print("16. OPERADOR IN con cadenas y listas")
texto = "La programación es el arte de crear algo de la nada."
# 'in' devuelve True si encuentra el substring en el texto
buscar = "arte" in texto
print("¿'arte' en texto?", buscar)

colores = ["rojo", "verde", "azul", "amarillo"]
# En contenedores (listas, tuplas, sets) revisa pertenencia del elemento
buscar_lista = "rojo" in colores
print("¿'rojo' en colores?", buscar_lista)
print()

# 17. Iterar lista con for (nombra semántico de la variable)
print("17. ITERAR LISTA (for color in colores)")
colores = ["rojo", "azul", "verde", "amarillo"]
print("---LISTADO DE COLORES---")
for color in colores:
    print(f"-{color}.")
print()

# 18. in en condicionales
print("18. IN en condicionales")
colores = ["rojo", "azul", "verde", "amarillo"]
color_buscado = "azul"
if color_buscado in colores:
    print(f"El color {color_buscado} está en la lista.")
else:
    print(f"El color {color_buscado} no está en la lista.")
print()

# 19. If anidados (nested if)
print("19. IF ANIDADOS")
try:
    # Entrada de usuario para evaluar diferentes rutas del if anidado
    numero = float(input("Introduzca un número (para ejemplo if anidado): "))
    # if principal
    if numero >= 0:
        # ifs anidados
        if numero == 0:
            print("El número es cero.")
        else:
            print("El número es positivo.")
        if numero > 10:
            print("El número es mayor que 10.")
        else:
            print("El número no es mayor que 10.")
    # else del if principal
    else:
        print("El número es negativo.")
        # otro if anidado
        if numero < -10:
            print("El número es menor que -10.")
        else:
            print("El número no es menor que -10.")
except ValueError:
    print("Entrada no válida para el ejemplo if anidado.")
print()

# 20. Bucles con continue
print("20. BUCLES CON continue")
colores = ["rojo", "azul", "verde", "amarillo"]
print("---LISTADO DE COLORES---")
for color in colores:
    if color == "azul" or color == "verde":
        continue  # Salta a la siguiente iteración cuando es 'azul' o 'verde'
    print(f"-Color {color}.")
print()

# 21. Ejemplo de fallo por orden incorrecto (continue colocado después)
print("21. FALLO DE FLUJO: ordenar mal continue")
colores = ["rojo", "azul", "verde", "amarillo"]
print("---LISTADO DE COLORES (orden erróneo)---")
for color in colores:
    print(f"-Color {color}.")
    if color == "azul" or color == "verde":
        continue  # Este continue no afecta a nada ya impreso; demuestra el fallo de orden
print()

# 22. Bucles con break
print("22. BUCLES CON break")
colores = ["rojo", "azul", "verde", "amarillo"]
print("---LISTADO DE COLORES---")
for color in colores:
    if color == "azul":
        break  # Finaliza el bucle al encontrar 'azul'
    print(f"-Color {color}.")
print()

# 23. BUCLE while con incremento
print("23. BUCLE while (incremento)")
i = 1
while i < 5:
    print(f"El valor del bucle es: {i}.")
    i += 1  # Incremento (paso) al final de cada iteración
print()

# 24. BUCLE while con decremento
print("24. BUCLE while (decremento)")
i = 10
while i > 6:
    print(f"El valor del bucle es: {i}.")
    i -= 1  # Decremento (paso) al final de cada iteración
print()

# 25. POSICIÓN DEL 'paso' (incremento antes o después)
print("25. POSICIÓN DEL PASO en while")
print("Paso después del print:")
j = 1
while j < 5:
    print(f"El valor del bucle es: {j}.")
    j += 1  # Paso después de imprimir

print("Paso antes del print:")
k = 1
while k < 5:
    k += 1  # Paso antes de imprimir
    print(f"El valor del bucle es: {k}.")
print()

# 26. Bucles infinitos (advertencia y ejemplo de while True)
print("26. EJEMPLO while True (emulación do-while) - controlado con break")
try:
    # Emulación de do-while: ejecuta al menos una vez y rompe con break
    numero = int(input("Ingrese un número (ejemplo while True): "))
    while True:
        print(f"El número ingresado es: {numero}.")
        numero += 1
        if numero >= 5:
            print("Bucle finalizado.")
            break
except ValueError:
    print("Entrada no válida para el ejemplo while True.")
print()

# 27. Bloque else con bucles (for)
print("27. BLOQUE else con for")
for i in range(5):
    print(f"El valor del bucle es: {i}.")
else:
    print("Frase del bloque else.")  # Se ejecuta al terminar el for sin break
print()

# 28. Bloque else con while
print("28. BLOQUE else con while")
try:
    # El else de un while también se ejecuta si no se interrumpe con break
    numero = int(input("Ingrese un número (para while..else ejemplo): "))
    while numero < 5:
        print(f"El número ingresado es: {numero}.")
        numero += 1
    else:
        print("Código desde el bloque else.")
except ValueError:
    print("Entrada no válida para el ejemplo while..else.")
print()

# 29. Iterando sobre múltiples secuencias / diccionario (items)
print("29. ITERANDO DICCIONARIO con items()")
camiseta = {
    "color": "rojo",
    "talla": "L",
    "precio": 100,
    "unidades": 10
}
print("camiseta.items() ->", camiseta.items())  # items() devuelve pares (clave, valor)
print("Iterando items (tuplas):")
for i in camiseta.items():
    print(i)  # Cada item es una tupla (clave, valor)
print()

print("Iterando clave, valor con desempaquetado:")
for clave, valor in camiseta.items():
    print(f"- {clave.capitalize()}: {valor}.")  # Desempaquetado directo clave/valor
print()

# 30. Iterando sobre múltiples secuencias / zip()
print("30. ITERANDO MÚLTIPLES SECUENCIAS con zip()")

colores = ["rojo", "azul", "verde"]
tallas = ["S", "M", "L"]
for color, talla in zip(colores, tallas):
    print(f"Color: {color}, Talla: {talla}")  # zip() itera en paralelo hasta el más corto
