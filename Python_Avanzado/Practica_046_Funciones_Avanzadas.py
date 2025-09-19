
"""
Tema: Todo Sobre Funciones en Python: def, lambda, decoradores y generadores
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora en profundidad las funciones en Python, desde su definición básica hasta conceptos avanzados como funciones lambda, decoradores y generadores. Se incluyen ejemplos prácticos y explicaciones detalladas para facilitar el aprendizaje.
"""

import math

# =============================================================================
# SECCIÓN 1: INTRODUCCIÓN A LAS FUNCIONES EN PYTHON
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 1: INTRODUCCIÓN A LAS FUNCIONES EN PYTHON".center(80))
print("="*80 + "\n")

print("### 1.1. ¿Qué es una Función y Por Qué Usarlas? ###\n")
# Comentario educativo: Una función es un bloque de código organizado y reutilizable
# que realiza una única acción relacionada. Su propósito principal es la modularización
# del código, lo que mejora la legibilidad, la reutilización y facilita la depuración.

def mi_primera_funcion():
    """Esta es una función simple que imprime un mensaje."""
    print("¡Hola desde mi primera función en Python!")
    print("Las funciones nos ayudan a organizar nuestro código.")

# Llamada a la función: Para ejecutar el código dentro de una función, debemos llamarla.
print("Llamando a mi_primera_funcion():")
mi_primera_funcion()
print("\nFunción ejecutada con éxito.\n")

print("### 1.2. Definición Básica de una Función (def) ###\n")
# Comentario educativo: Las funciones se definen usando la palabra clave 'def',
# seguida del nombre de la función, paréntesis '()' y dos puntos ':'.
# El cuerpo de la función debe estar indentado.

def saludar(nombre):
    """Esta función toma un nombre como argumento y saluda."""
    print(f"¡Hola, {nombre}! Encantado de conocerte.")

# Las funciones pueden aceptar argumentos (parámetros de entrada).
print("Llamando a saludar('Alan'):")
saludar("Alan")
print("Llamando a saludar('Gabriela'):")
saludar("Gabriela")
print("\n")

print("### 1.3. El Concepto de 'return' ###\n")
# Comentario educativo: La declaración 'return' se usa para salir de una función
# y devolver un valor. Si no se especifica un 'return', la función devuelve 'None' implícitamente.

def sumar(a, b):
    """Esta función suma dos números y devuelve el resultado."""
    resultado = a + b
    return resultado

def restar(a, b):
    """Esta función resta dos números e imprime el resultado, pero no devuelve nada explícitamente."""
    print(f"La resta de {a} y {b} es: {a - b}")
    # No hay 'return' explícito, por lo que devolverá None.

# Usando la función sumar con 'return'.
print("Llamando a sumar(10, 5):")
resultado_suma = sumar(10, 5)
print(f"El resultado de la suma es: {resultado_suma}.")

# Usando la función restar sin 'return' explícito.
print("\nLlamando a restar(20, 7):")
resultado_resta = restar(20, 7)
print(f"El valor devuelto por restar es: {resultado_resta}. (Es None porque no hay return explícito)\n")

# =============================================================================
# SECCIÓN 2: ARGUMENTOS DE FUNCIONES
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 2: ARGUMENTOS DE FUNCIONES".center(80))
print("="*80 + "\n")

print("### 2.1. Argumentos Posicionales y de Palabra Clave ###\n")
# Comentario educativo: Los argumentos posicionales se pasan en el orden en que se definen.
# Los argumentos de palabra clave se pasan especificando el nombre del parámetro, lo que
# permite cambiar el orden y mejorar la legibilidad.

def describir_persona(nombre, edad, ciudad):
    """Describe a una persona usando argumentos posicionales y de palabra clave."""
    print(f"Nombre: {nombre}, Edad: {edad}, Ciudad: {ciudad}")

print("Llamada con argumentos posicionales:")
describir_persona("Ana", 30, "Madrid")

print("\nLlamada con argumentos de palabra clave (orden diferente):")
describir_persona(ciudad="Barcelona", nombre="Luis", edad=25)

print("\nLlamada mixta (posicionales primero, luego palabra clave):")
describir_persona("Marta", 40, ciudad="Valencia")

# Manejo de errores educativo: Intentar pasar un argumento posicional después de uno de palabra clave
# resultará en un SyntaxError.
try:
    print("\nIntentando llamada inválida (posicional después de palabra clave):")
    describir_persona(nombre="Pedro", 50, "Sevilla") # Esto causaría un error
except SyntaxError as e:
    print(f"ERROR ESPERADO: {e}. Los argumentos posicionales deben ir antes que los de palabra clave.\n")
except TypeError as e:
    print(f"ERROR ESPERADO: {e}. Los argumentos posicionales deben ir antes que los de palabra clave.\n")

print("### 2.2. Valores por Defecto en Argumentos ###\n")
# Comentario educativo: Puedes asignar valores por defecto a los parámetros.
# Esto hace que el argumento sea opcional. Los argumentos con valor por defecto
# deben ir después de los argumentos sin valor por defecto.

def configurar_impresion(mensaje, prefijo="INFO", mayusculas=False):
    """Imprime un mensaje con un prefijo y opción de mayúsculas."""
    if mayusculas:
        print(f"[{prefijo}]: {mensaje.upper()}")
    else:
        print(f"[{prefijo}]: {mensaje}")

print("Llamada con valores por defecto:")
configurar_impresion("Esto es un mensaje normal.")

print("\nLlamada sobrescribiendo el prefijo:")
configurar_impresion("Mensaje de advertencia.", prefijo="ADVERTENCIA")

print("\nLlamada activando mayúsculas:")
configurar_impresion("Mensaje importante.", mayusculas=True)

print("\nLlamada con todos los argumentos especificados:")
configurar_impresion("Error crítico.", prefijo="ERROR", mayusculas=True)
print("\n")

print("### 2.3. Argumentos Arbitrarios (*args y **kwargs) ###\n")
# Comentario educativo: *args permite a una función aceptar un número variable
# de argumentos posicionales, que se empaquetan en una tupla.
# **kwargs permite aceptar un número variable de argumentos de palabra clave,
# que se empaquetan en un diccionario.

print("#### 2.3.1. *args (Argumentos Posicionales Variables) ####\n")

def listar_elementos(*elementos):
    """Imprime todos los elementos pasados como argumentos posicionales."""
    print(f"Tipo de 'elementos': {type(elementos)}")
    print("Elementos recibidos:")
    for i, elemento in enumerate(elementos):
        print(f"  {i+1}. {elemento}")

print("Llamando con varios elementos:")
listar_elementos("manzana", "pera", "uva", "naranja")

print("\nLlamando con números:")
listar_elementos(10, 20, 30, 40, 50)

print("\nLlamando sin elementos:")
listar_elementos()
print("\n")

print("#### 2.3.2. **kwargs (Argumentos de Palabra Clave Variables) ####\n")

def mostrar_perfil(**datos):
    """Muestra un perfil de usuario a partir de argumentos de palabra clave."""
    print(f"Tipo de 'datos': {type(datos)}")
    if datos:
        print("Detalles del perfil:")
        for clave, valor in datos.items():
            print(f"  {clave.replace('_', ' ').title()}: {valor}")
    else:
        print("No se proporcionaron datos para el perfil.")

print("Llamando con datos de usuario:")
mostrar_perfil(nombre="Carlos", edad=28, ciudad="México", ocupacion="Ingeniero")

print("\nLlamando con datos de producto:")
mostrar_perfil(producto="Laptop", marca="TechCorp", precio=1200.50, stock=True)

print("\nLlamando sin datos:")
mostrar_perfil()
print("\n")

print("#### 2.3.3. Combinando *args y **kwargs ####\n")
# Comentario educativo: Cuando se usan juntos, *args debe ir antes de **kwargs.
# Esto permite una gran flexibilidad en la definición de funciones.

def funcion_flexible(arg_fijo, *args, **kwargs):
    """Demuestra el uso combinado de argumentos fijos, *args y **kwargs."""
    print(f"Argumento fijo: {arg_fijo}")
    print(f"Argumentos posicionales variables (*args): {args}")
    print(f"Argumentos de palabra clave variables (**kwargs): {kwargs}")

print("Llamada con todos los tipos de argumentos:")
funcion_flexible("Valor Fijo", 1, 2, 3, clave1="valorA", clave2="valorB")

print("\nLlamada solo con argumento fijo y *args:")
funcion_flexible("Otro Fijo", "a", "b")

print("\nLlamada solo con argumento fijo y **kwargs:")
funcion_flexible("Último Fijo", color="rojo", tamaño="grande")

# Manejo de errores educativo: El orden es crucial. **kwargs antes de *args es un SyntaxError.
try:
    print("\nIntentando definir una función con **kwargs antes de *args (ERROR ESPERADO):")
    # def funcion_mal_orden(**kwargs, *args): pass # Esto causaría un SyntaxError
    print("  (La definición comentada causaría un SyntaxError: arguments cannot follow var-keyword argument)")
except SyntaxError as e:
    print(f"ERROR ESPERADO: {e}\n")
print("\n")

# =============================================================================
# SECCIÓN 3: FUNCIONES ANÓNIMAS (LAMBDA)
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 3: FUNCIONES ANÓNIMAS (LAMBDA)".center(80))
print("="*80 + "\n")

print("### 3.1. Sintaxis y Uso Básico de Lambda ###\n")
# Comentario educativo: Las funciones lambda son pequeñas funciones anónimas.
# Se definen con la palabra clave 'lambda', pueden tomar cualquier número de argumentos,
# pero solo pueden tener una expresión. Son útiles para operaciones simples y rápidas.

# Sintaxis: lambda argumentos: expresión

# Ejemplo 1: Suma de dos números
sumar_lambda = lambda x, y: x + y
print(f"Suma con lambda (5, 3): {sumar_lambda(5, 3)}")

# Ejemplo 2: Cuadrado de un número
cuadrado_lambda = lambda x: x * x
print(f"Cuadrado con lambda (7): {cuadrado_lambda(7)}")

# Ejemplo 3: Concatenar cadenas
concatenar_lambda = lambda s1, s2: s1 + " " + s2
print(f"Concatenar con lambda ('Hola', 'Mundo'): {concatenar_lambda('Hola', 'Mundo')}\n")

print("### 3.2. Lambda con Funciones de Orden Superior (map, filter, sorted) ###\n")
# Comentario educativo: Las funciones lambda son frecuentemente usadas con funciones
# de orden superior como `map()`, `filter()` y `sorted()` porque permiten definir
# la lógica de transformación o filtrado de forma concisa en una sola línea.

# Lista de números para ejemplos
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Lista original de números: {numeros}\n")

print("#### 3.2.1. Usando lambda con map() ####\n")
# Comentario educativo: `map()` aplica una función a cada elemento de un iterable
# y devuelve un iterador con los resultados.

# Duplicar cada número
duplicados = list(map(lambda x: x * 2, numeros))
print(f"Números duplicados (map con lambda): {duplicados}")

# Convertir números a cadenas
cadenas = list(map(lambda x: str(x) + 's', numeros))
print(f"Números como cadenas (map con lambda): {cadenas}\n")

print("#### 3.2.2. Usando lambda con filter() ####\n")
# Comentario educativo: `filter()` construye un iterador a partir de elementos
# de un iterable para los que una función devuelve True.

# Filtrar números pares
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f"Números pares (filter con lambda): {pares}")

# Filtrar números mayores que 5
mayores_que_5 = list(filter(lambda x: x > 5, numeros))
print(f"Números mayores que 5 (filter con lambda): {mayores_que_5}\n")

print("#### 3.2.3. Usando lambda con sorted() ####\n")
# Comentario educativo: `sorted()` devuelve una nueva lista ordenada de los elementos
# de un iterable. El argumento `key` puede ser una función lambda para definir el criterio de ordenación.

# Lista de tuplas (nombre, edad)
personas = [("Ana", 30), ("Carlos", 25), ("Beatriz", 35), ("David", 25)]
print(f"Lista original de personas: {personas}")

# Ordenar por edad (ascendente)
ordenado_por_edad = sorted(personas, key=lambda p: p[1])
print(f"Ordenado por edad (asc): {ordenado_por_edad}")

# Ordenar por edad (descendente) y luego por nombre (ascendente) para desempates
ordenado_complejo = sorted(personas, key=lambda p: (-p[1], p[0]))
print(f"Ordenado por edad (desc) y nombre (asc): {ordenado_complejo}\n")

# =============================================================================
# SECCIÓN 4: DECORADORES EN PYTHON
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 4: DECORADORES EN PYTHON".center(80))
print("="*80 + "\n")

print("### 4.1. Concepto de Funciones de Orden Superior ###\n")
# Comentario educativo: Una función de orden superior es una función que toma
# una o más funciones como argumentos, o devuelve una función como resultado.
# Los decoradores son un caso especial de funciones de orden superior.

def ejecutar_funcion(func):
    """Toma una función como argumento y la ejecuta."""
    print("Iniciando ejecución de la función...")
    func()
    print("Finalizando ejecución de la función.\n")

def mi_funcion_simple():
    print("  -> ¡Soy una función simple siendo ejecutada!")

print("Demostración de función de orden superior:")
ejecutar_funcion(mi_funcion_simple)

print("### 4.2. Creando un Decorador Básico ###\n")
# Comentario educativo: Un decorador es una función que envuelve a otra función,
# extendiendo su comportamiento sin modificarla permanentemente. Se usa con la sintaxis '@'.

def mi_decorador(func):
    """Este decorador añade mensajes antes y después de la ejecución de una función."""
    def funcion_envoltura(*args, **kwargs):
        print("--- Antes de ejecutar la función decorada ---")
        resultado = func(*args, **kwargs) # Ejecuta la función original
        print("--- Después de ejecutar la función decorada ---\n")
        return resultado
    return funcion_envoltura

@mi_decorador
def saludar_decorado(nombre):
    """Función que saluda, ahora decorada."""
    print(f"  ¡Hola, {nombre}!")
    return f"Saludo a {nombre}"

@mi_decorador
def sumar_decorado(a, b):
    """Función que suma, ahora decorada."""
    res = a + b
    print(f"  La suma es: {res}")
    return res

print("Llamando a la función 'saludar_decorado':")
saludar_decorado("Mundo")

print("Llamando a la función 'sumar_decorado':")
sumar_decorado(10, 20)

# Funcionalidad extra: Un decorador para medir el tiempo de ejecución.
import time

def medir_tiempo(func):
    """Decorador que mide el tiempo de ejecución de una función."""
    def envoltura(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"Tiempo de ejecución de '{func.__name__}': {fin - inicio:.4f} segundos.\n")
        return resultado
    return envoltura

@medir_tiempo
def tarea_larga(n):
    """Simula una tarea que toma tiempo."""
    print(f"  Realizando tarea larga con {n} iteraciones...")
    suma = 0
    for i in range(n):
        suma += i
    return suma

print("Demostración del decorador 'medir_tiempo':")
tarea_larga(1000000)

print("### 4.3. Decoradores con Argumentos ###\n")
# Comentario educativo: Para pasar argumentos a un decorador, necesitamos una capa
# adicional de funciones. El decorador se convierte en una función que devuelve un decorador.

def repetir(num_veces):
    """Decorador que repite la ejecución de una función un número de veces."""
    def decorador_real(func):
        def envoltura(*args, **kwargs):
            print(f"--- Ejecutando '{func.__name__}' {num_veces} veces ---")
            resultados = []
            for _ in range(num_veces):
                resultados.append(func(*args, **kwargs))
            print(f"--- '{func.__name__}' finalizado ---\n")
            return resultados
        return envoltura
    return decorador_real

@repetir(num_veces=3)
def decir_hola():
    """Función simple para ser repetida."""
    print("  ¡Hola otra vez!")
    return "Hola"

@repetir(num_veces=2)
def generar_numero_aleatorio(limite):
    """Genera un número aleatorio hasta un límite dado."""
    import random
    num = random.randint(1, limite)
    print(f"  Número aleatorio generado: {num}")
    return num

print("Demostración del decorador 'repetir':")
decir_hola()
generar_numero_aleatorio(100)

# =============================================================================
# SECCIÓN 5: GENERADORES EN PYTHON
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 5: GENERADORES EN PYTHON".center(80))
print("="*80 + "\n")

print("### 5.1. Concepto de Generadores y la Palabra Clave 'yield' ###\n")
# Comentario educativo: Los generadores son funciones que pueden pausar su ejecución
# y reanudarla más tarde, manteniendo su estado. En lugar de 'return', usan 'yield'
# para producir una secuencia de resultados uno a la vez, lo que los hace muy eficientes
# en memoria para grandes conjuntos de datos.

def mi_generador_simple():
    """Un generador que produce una secuencia de números."""
    print("  -> Iniciando generador")
    yield 1
    print("  -> Pausado y reanudado, produciendo 2")
    yield 2
    print("  -> Pausado y reanudado, produciendo 3")
    yield 3
    print("  -> Finalizando generador")

print("Creando un objeto generador:")
gen = mi_generador_simple()
print(f"Tipo de objeto: {type(gen)}\n")

print("Iterando sobre el generador con next():")
print(f"Primer valor: {next(gen)}")
print("  (Aquí se pueden hacer otras operaciones mientras el generador está pausado)")
print(f"Segundo valor: {next(gen)}")
print(f"Tercer valor: {next(gen)}")

# Manejo de errores educativo: Cuando un generador se agota, next() lanza StopIteration.
try:
    print("\nIntentando obtener un cuarto valor (ERROR ESPERADO):")
    next(gen)
except StopIteration:
    print("  ERROR ESPERADO: StopIteration. El generador ha terminado de producir valores.\n")

print("### 5.2. Generadores para Secuencias Infinitas o Grandes ###\n")
# Comentario educativo: Los generadores son ideales para trabajar con secuencias
# que son demasiado grandes para caber en la memoria o que son potencialmente infinitas.

def numeros_pares_infinitos():
    """Generador de números pares infinitos."""
    num = 0
    while True:
        yield num
        num += 2

print("Demostración de generador infinito (primeros 5 pares):")
generador_pares = numeros_pares_infinitos()
for _ in range(5):
    print(f"  Par: {next(generador_pares)}")
print("  (Se detiene después de 5 para evitar un bucle infinito en el ejemplo)\n")

# Funcionalidad extra: Generador de la secuencia de Fibonacci.
def fibonacci_generador():
    """Generador de la secuencia de Fibonacci."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print("Demostración del generador de Fibonacci (primeros 10 números):")
fib_gen = fibonacci_generador()
for _ in range(10):
    print(f"  Fibonacci: {next(fib_gen)}")
print("\n")

print("### 5.3. Expresiones Generadoras ###\n")
# Comentario educativo: Las expresiones generadoras son una forma concisa de crear
# generadores en una sola línea, similar a las comprensiones de lista pero usando
# paréntesis en lugar de corchetes. Son más eficientes en memoria que las comprensiones
# de lista para iterables grandes porque no construyen la lista completa en memoria.

# Ejemplo: Cuadrados de números del 0 al 9
cuadrados_gen = (x * x for x in range(10))
print(f"Tipo de objeto: {type(cuadrados_gen)}")
print("Cuadrados generados (expresión generadora):")
for cuadrado in cuadrados_gen:
    print(f"  {cuadrado}")
print("\n")

# =============================================================================
# SECCIÓN 6: FUNCIONALIDADES AVANZADAS Y MEJORES PRÁCTICAS
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 6: FUNCIONALIDADES AVANZADAS Y MEJORES PRÁCTICAS".center(80))
print("="*80 + "\n")

print("### 6.1. Anotaciones de Tipo (Type Hints) ###\n")
# Comentario educativo: Las anotaciones de tipo mejoran la legibilidad del código
# y permiten herramientas de análisis estático (como MyPy) para detectar errores
# antes de la ejecución. No afectan el comportamiento en tiempo de ejecución.

def dividir_numeros(dividendo: float, divisor: float) -> float:
    """Divide dos números y devuelve el resultado. Incluye manejo de errores."""
    try:
        return dividendo / divisor
    except ZeroDivisionError:
        print("  ERROR: No se puede dividir por cero.")
        return float('nan') # Not a Number

print("Demostración de anotaciones de tipo y manejo de errores:")
print(f"Resultado de 10 / 2: {dividir_numeros(10.0, 2.0)}")
print(f"Resultado de 5 / 0: {dividir_numeros(5.0, 0.0)}")
print(f"Resultado de 7 / 3: {dividir_numeros(7, 3):.2f}\n") # Python coercion handles int to float

print("### 6.2. Docstrings y Ayuda Integrada ###\n")
# Comentario educativo: Los docstrings son cadenas de documentación que se usan
# para explicar el propósito de módulos, clases, funciones y métodos. Son accesibles
# a través de `help()` o el atributo `__doc__`.

def funcion_con_docstring(param1, param2):
    """Esta es una función de ejemplo con un docstring.

    Args:
        param1 (int): El primer parámetro entero.
        param2 (str): El segundo parámetro de cadena.

    Returns:
        str: Una cadena que combina los parámetros.
    """
    return f"Parámetro 1: {param1}, Parámetro 2: {param2}"

print("Accediendo al docstring de la función_con_docstring:")
print(funcion_con_docstring.__doc__)
print("\nUsando help() para obtener información (salida completa):\n")
help(funcion_con_docstring)
print("\n")

print("### 6.3. Funciones Recursivas ###\n")
# Comentario educativo: Una función recursiva es aquella que se llama a sí misma
# para resolver un problema. Es fundamental tener una condición base para evitar
# bucles infinitos y desbordamiento de pila (Stack Overflow).

def factorial(n: int) -> int:
    """Calcula el factorial de un número entero positivo de forma recursiva."""
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n == 0 or n == 1:
        return 1  # Condición base
    else:
        return n * factorial(n - 1) # Llamada recursiva

print("Demostración de función recursiva (factorial):")
print(f"Factorial de 5: {factorial(5)}") # 5 * 4 * 3 * 2 * 1 = 120
print(f"Factorial de 0: {factorial(0)}")

# Manejo de errores educativo: Intentar con un número negativo.
try:
    print("\nIntentando factorial de -3 (ERROR ESPERADO):")
    factorial(-3)
except ValueError as e:
    print(f"  ERROR ESPERADO: {e}\n")

# =============================================================================
# SECCIÓN 7: EJERCICIOS PRÁCTICOS Y DESAFÍOS
# =============================================================================

print("\n" + "="*80)
print("SECCIÓN 7: EJERCICIOS PRÁCTICOS Y DESAFÍOS".center(80))
print("="*80 + "\n")

print("### 7.1. Desafío: Calculadora Flexible ###\n")
# Comentario educativo: Crea una función 'calculadora' que acepte una operación
# (suma, resta, multiplicacion, division) como cadena y un número variable de
# argumentos numéricos. Debe usar *args y manejo de errores para división por cero.

def calculadora(operacion: str, *numeros: float) -> float:
    """Realiza una operación matemática con un número variable de argumentos.

    Args:
        operacion (str): La operación a realizar ('suma', 'resta', 'multiplicacion', 'division').
        *numeros (float): Los números sobre los que se realizará la operación.

    Returns:
        float: El resultado de la operación.
    """
    if not numeros:
        print("  ERROR: Se requiere al menos un número para realizar la operación.")
        return float('nan')

    if operacion == 'suma':
        return sum(numeros)
    elif operacion == 'resta':
        res = numeros[0]
        for num in numeros[1:]:
            res -= num
        return res
    elif operacion == 'multiplicacion':
        res = 1
        for num in numeros:
            res *= num
        return res
    elif operacion == 'division':
        if 0 in numeros[1:]:
            print("  ERROR: No se puede dividir por cero en los divisores subsiguientes.")
            return float('nan')
        if numeros[0] == 0 and len(numeros) > 1:
            print("  ADVERTENCIA: El primer número es cero, la división puede no ser significativa.")
        res = numeros[0]
        for num in numeros[1:]:
            if num == 0:
                print("  ERROR: División por cero detectada.")
                return float('nan')
            res /= num
        return res
    else:
        print(f"  ERROR: Operación '{operacion}' no reconocida.")
        return float('nan')

print("Probando la calculadora flexible:")
print(f"Suma de 1, 2, 3, 4: {calculadora('suma', 1, 2, 3, 4)}")
print(f"Resta de 10, 2, 3: {calculadora('resta', 10, 2, 3)}")
print(f"Multiplicación de 2, 3, 4: {calculadora('multiplicacion', 2, 3, 4)}")
print(f"División de 100, 5, 2: {calculadora('division', 100, 5, 2)}")
print(f"División por cero (esperado ERROR): {calculadora('division', 10, 0)}")
print(f"Operación inválida (esperado ERROR): {calculadora('potencia', 2, 3)}")
print(f"Sin números (esperado ERROR): {calculadora('suma')}\n")

print("### 7.2. Desafío: Decorador de Registro ###\n")
# Comentario educativo: Crea un decorador 'log_llamada' que imprima el nombre
# de la función, sus argumentos y el valor de retorno cada vez que se llama.

def log_llamada(func):
    """Decorador que registra las llamadas a funciones, sus argumentos y resultados."""
    def envoltura(*args, **kwargs):
        args_str = ', '.join(map(repr, args))
        kwargs_str = ', '.join(f"{k}={repr(v)}" for k, v in kwargs.items())
        all_args = ', '.join(filter(None, [args_str, kwargs_str]))

        print(f"[LOG] Llamando a '{func.__name__}' con argumentos: ({all_args})")
        resultado = func(*args, **kwargs)
        print(f"[LOG] '{func.__name__}' devolvió: {repr(resultado)}\n")
        return resultado
    return envoltura

@log_llamada
def multiplicar(a, b):
    """Multiplica dos números."""
    return a * b

@log_llamada
def saludar_personalizado(nombre, saludo="Hola"):
    """Saluda a una persona con un saludo personalizado."""
    return f"{saludo}, {nombre}!"

print("Probando el decorador de registro 'log_llamada':")
multiplicar(4, 6)
saludar_personalizado("Elena", saludo="Buenos días")
saludar_personalizado("Juan")

print("\n" + "="*80)
print("FIN DEL SCRIPT".center(80))
print("="*80 + "\n")


