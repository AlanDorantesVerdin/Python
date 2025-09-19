""" Practica 16: Conversiones de Tipos con Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Conversión implícita
print("\n1. CONVERSIÓN IMPLÍCITA")

numero_1 = 10  # int
numero_2 = 20.5  # float
resultado_implícito = numero_1 + numero_2  # El int se convierte a float automáticamente
print("Resultado de 10 + 20.5:", resultado_implícito)
print("Tipo de resultado:", type(resultado_implícito))
print()

# 2. Uso de input sin conversión
print("2. INPUT sin conversión (strings) concatenados")

num1_str = input("Introduzca el primer número: ")
num2_str = input("Introduzca el segundo número: ")
suma_str = num1_str + num2_str  # Esto concatenará strings
print(f"Resultado (concat): {suma_str}")
print(f"Tipos: num1_str={type(num1_str)}, num2_str={type(num2_str)}, suma_str={type(suma_str)}")
print()

# 3. Conversión explícita a int
print("3. CONVERSIÓN EXPLÍCITA A int")

num1_int = int(input("Introduzca el primer número: "))
num2_int = int(input("Introduzca el segundo número: "))
suma_int = num1_int + num2_int
print(f"Resultado suma int: {suma_int}")
print(f"Tipos: num1_int={type(num1_int)}, num2_int={type(num2_int)}, suma_int={type(suma_int)}")
print()

# 4. Conversión explícita a float para decimales
print("4. CONVERSIÓN A float (para manejar decimales)")

num1_float = float(input("Introduzca un número, puede ser decimal: "))
num2_float = float(input("Introduzca otro número, puede ser decimal: "))
suma_float = num1_float + num2_float
print(f"Número 1: {num1_float}")
print(f"Número 2: {num2_float}")
print(f"Suma: {suma_float}")
print()

# 5. Conversión a bool
print("5. CONVERTIR A bool()")

interruptor = 1
print("bool(1) →", bool(interruptor))

interruptor = 0
print("bool(0) →", bool(interruptor))
print()

saludo = "Hola"
print(f"bool('Hola') → {bool(saludo)}")

saludo_vacio = ""
print(f"bool('') → {bool(saludo_vacio)}")
print()

# 6. Conversión a str
print("6. CONVERTIR int A str")

numero = 1000
cadena = str(numero)
print("Valor:", cadena, "Tipo:", type(cadena))
print()

# 7. Conversión numérica a representaciones especiales
print("7. CONVERSIONES HEX, OCT, BIN")

decimal = 1000
print("hex(1000):", hex(decimal))
print("oct(1000):", oct(decimal))
print("bin(1000):", bin(decimal))
print()

# 8. Manejo de posibles errores en conversiones
print("8. ERRORES EN CONVERSIONES")

# Intentar convertir str con decimal a int → Error
try:
    valor_riesgo = int(input("Introduce un número con decimal, ej. 14.678: "))
except ValueError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()
