""" Practica 43: El módulo math de Python para principiantes """
# Autor: Alan
# Fecha: 2025-09-18

# 1. ¿Qué es el módulo math?
print("1. INTRODUCCIÓN AL MÓDULO MATH")

# El módulo math proporciona funciones matemáticas avanzadas
# Debe importarse antes de usarse
import math

print("El módulo math contiene funciones matemáticas avanzadas")
print("Se debe importar con: import math")
print()

# 2. Función sqrt() - Raíz cuadrada
print("2. FUNCIÓN SQRT() - RAÍZ CUADRADA")

# Calcula la raíz cuadrada de un número
numero = 9
raiz = math.sqrt(numero)
print(f"La raíz cuadrada de {numero} es {raiz}")

# Más ejemplos de raíz cuadrada
numeros_ejemplo = [4, 16, 25, 36, 49]
print("Raíces cuadradas de varios números:")
for num in numeros_ejemplo:
    print(f"√{num} = {math.sqrt(num)}")
print()

# 3. Constantes matemáticas importantes
print("3. CONSTANTES MATEMÁTICAS")

# Pi (π) - relación entre circunferencia y diámetro
print(f"Pi (π): {math.pi}")

# Euler (e) - base del logaritmo natural
print(f"Euler (e): {math.e}")

# Tau (τ) - 2 * pi
print(f"Tau (τ): {math.tau}")

# Infinito
print(f"Infinito: {math.inf}")
print()

# 4. Funciones trigonométricas
print("4. FUNCIONES TRIGONOMÉTRICAS")

# Las funciones trigonométricas trabajan con radianes
angulo_grados = 45
angulo_radianes = math.radians(angulo_grados)  # Convertir grados a radianes

print(f"Ángulo: {angulo_grados}° = {angulo_radianes:.4f} radianes")
print(f"Seno: {math.sin(angulo_radianes):.4f}")
print(f"Coseno: {math.cos(angulo_radianes):.4f}")
print(f"Tangente: {math.tan(angulo_radianes):.4f}")

# Conversión de radianes a grados
print(f"Conversión inversa: {math.degrees(angulo_radianes)}°")
print()

# 5. Funciones de potencia y logaritmos
print("5. POTENCIAS Y LOGARITMOS")

# Potencia con base e
numero = 2
exponencial = math.exp(numero)
print(f"e^{numero} = {exponencial:.4f}")

# Logaritmo natural (base e)
logaritmo_natural = math.log(exponencial)
print(f"ln({exponencial:.4f}) = {logaritmo_natural:.4f}")

# Logaritmo base 10
numero_log = 100
logaritmo_10 = math.log10(numero_log)
print(f"log₁₀({numero_log}) = {logaritmo_10}")

# Logaritmo con base personalizada
logaritmo_base_2 = math.log(8, 2)  # log₂(8)
print(f"log₂(8) = {logaritmo_base_2}")
print()

# 6. Funciones de redondeo y valor absoluto
print("6. REDONDEO Y VALOR ABSOLUTO")

numero_decimal = 3.7
numero_negativo = -5.2

# Redondeo hacia arriba (techo)
print(f"Techo de {numero_decimal}: {math.ceil(numero_decimal)}")

# Redondeo hacia abajo (piso)
print(f"Piso de {numero_decimal}: {math.floor(numero_decimal)}")

# Truncar (eliminar parte decimal)
print(f"Truncar {numero_decimal}: {math.trunc(numero_decimal)}")

# Valor absoluto
print(f"Valor absoluto de {numero_negativo}: {math.fabs(numero_negativo)}")
print()

# 7. Funciones de factorial y combinaciones
print("7. FACTORIAL Y COMBINACIONES")

# Factorial de un número
numero_factorial = 5
factorial = math.factorial(numero_factorial)
print(f"{numero_factorial}! = {factorial}")

# Combinaciones (n choose k)
n, k = 10, 3
combinaciones = math.comb(n, k)
print(f"C({n},{k}) = {combinaciones}")

# Permutaciones
permutaciones = math.perm(n, k)
print(f"P({n},{k}) = {permutaciones}")
print()

# 8. Funciones hiperbólicas
print("8. FUNCIONES HIPERBÓLICAS")

x = 1
print(f"Seno hiperbólico de {x}: {math.sinh(x):.4f}")
print(f"Coseno hiperbólico de {x}: {math.cosh(x):.4f}")
print(f"Tangente hiperbólica de {x}: {math.tanh(x):.4f}")
print()

# 9. Ejemplo práctico: Calculadora de área de círculo
print("9. EJEMPLO PRÁCTICO: ÁREA DE CÍRCULO")

def calcular_area_circulo(radio):
    """Calcula el área de un círculo usando π del módulo math"""
    area = math.pi * radio ** 2
    return area

def calcular_circunferencia(radio):
    """Calcula la circunferencia de un círculo"""
    circunferencia = 2 * math.pi * radio
    return circunferencia

# Ejemplo de uso
radio_ejemplo = 5
area = calcular_area_circulo(radio_ejemplo)
circunferencia = calcular_circunferencia(radio_ejemplo)

print(f"Para un círculo con radio {radio_ejemplo}:")
print(f"Área: {area:.2f} unidades cuadradas")
print(f"Circunferencia: {circunferencia:.2f} unidades")
print()

# 10. Ejemplo práctico: Calculadora científica básica
print("10. CALCULADORA CIENTÍFICA BÁSICA")

def calculadora_cientifica():
    """Función que demuestra varias operaciones del módulo math"""
    
    # Datos de ejemplo
    numeros = [4, 9, 16, 25]
    angulo = 30  # grados
    
    print("=== CALCULADORA CIENTÍFICA ===")
    
    # Raíces cuadradas
    print("Raíces cuadradas:")
    for num in numeros:
        print(f"  √{num} = {math.sqrt(num)}")
    
    # Trigonometría
    angulo_rad = math.radians(angulo)
    print(f"\nTrigonometría para {angulo}°:")
    print(f"  sen({angulo}°) = {math.sin(angulo_rad):.4f}")
    print(f"  cos({angulo}°) = {math.cos(angulo_rad):.4f}")
    print(f"  tan({angulo}°) = {math.tan(angulo_rad):.4f}")
    
    # Logaritmos
    print(f"\nLogaritmos:")
    print(f"  ln(e) = {math.log(math.e):.4f}")
    print(f"  log₁₀(100) = {math.log10(100)}")
    print(f"  log₂(16) = {math.log(16, 2)}")

# Ejecutar la calculadora
calculadora_cientifica()
print()

# 11. Manejo de errores comunes
print("11. MANEJO DE ERRORES COMUNES")

# Error al calcular raíz cuadrada de número negativo
try:
    resultado_error = math.sqrt(-1)
except ValueError as e:
    print(f"Error capturado: {e}")

# Error al calcular logaritmo de número no positivo
try:
    resultado_error = math.log(0)
except ValueError as e:
    print(f"Error capturado: {e}")

# Error al calcular factorial de número negativo
try:
    resultado_error = math.factorial(-1)
except ValueError as e:
    print(f"Error capturado: {e}")
print()

# 12. Comparación con operadores básicos
print("12. COMPARACIÓN CON OPERADORES BÁSICOS")

numero = 8

# Potencia con ** vs math.pow()
print(f"8² con **: {numero ** 2}")
print(f"8² con math.pow(): {math.pow(numero, 2)}")

# Valor absoluto con abs() vs math.fabs()
numero_negativo = -7.5
print(f"Valor absoluto con abs(): {abs(numero_negativo)}")
print(f"Valor absoluto con math.fabs(): {math.fabs(numero_negativo)}")

print("\nDiferencia: math.fabs() siempre devuelve float, abs() mantiene el tipo")
print()

# 13. Funciones útiles adicionales
print("13. FUNCIONES ADICIONALES ÚTILES")

# Distancia euclidiana entre dos puntos
x1, y1 = 0, 0
x2, y2 = 3, 4
distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"Distancia entre ({x1},{y1}) y ({x2},{y2}): {distancia}")

# Usando math.hypot() para lo mismo (más eficiente)
distancia_hypot = math.hypot(x2 - x1, y2 - y1)
print(f"Distancia con math.hypot(): {distancia_hypot}")

# Máximo común divisor
a, b = 48, 18
mcd = math.gcd(a, b)
print(f"MCD de {a} y {b}: {mcd}")

print("\nEl módulo math es esencial para cálculos matemáticos avanzados en Python")
