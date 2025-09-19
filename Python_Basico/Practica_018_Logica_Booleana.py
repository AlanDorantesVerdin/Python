""" Practica 17: Expresiones de lógica booleana con Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Comparaciones básicas
print("\n1. COMPARACIONES BÁSICAS")

a = 10
b = 15
comparacion = a == b  # ¿a es igual a b?
print("¿a == b ?", comparacion)  # False

a = 15
b = 15
comparacion = a == b
print("¿a == b con valores iguales?", comparacion)  # True
print()

# 2. Operador lógico AND
print("2. OPERADOR LÓGICO AND")

a = 15
b = 17
c = 13

comparacion_1 = (a < b) and (b > c)  # ambas expresiones True ⇒ True
comparacion_2 = (a > b) and (b > c)  # primera False ⇒ todo False

print("a < b and b > c →", comparacion_1)  # True
print("a > b and b > c →", comparacion_2)  # False
print()

# 3. Operador lógico OR
print("3. OPERADOR LÓGICO OR")

comparacion_3 = (a < b) or (b > c)  # al menos una True ⇒ True
comparacion_4 = (a == b) or (b < c)  # ambas False ⇒ False

print("a < b or b > c →", comparacion_3)  # True
print("a == b or b < c →", comparacion_4)  # False
print()

# 4. Operador lógico NOT
print("4. OPERADOR LÓGICO NOT")

a = 5
b = 3
comparacion = (a == b)  # False
print("a == b →", comparacion)

comparacion_not = not (a == b)  # invierte el resultado
print("not (a == b) →", comparacion_not)  # True
print()

# 5. Expresión más compleja con combinaciones y paréntesis
print("5. EXPRESIÓN COMPLEJA")

expresion = not (10 > 7 and (10 == 11 or 11 != 10))
print("Resultado de not (10 > 7 and (10 == 11 or 11 != 10)) →", expresion)  # False
print()

# 6. Buenas prácticas y notas adicionales
print("6. NOTAS ADICIONALES")

# - Usa paréntesis para dejar claro el orden de evaluación en expresiones complejas.
# - Preferible escribir comparaciones más simples y luego combinarlas (mejor legibilidad).
# - Evitar anidar demasiadas expresiones sin comentar o dividir.
# - Recuerda que los operadores lógicos tienen precedencia: NOT > AND > OR.