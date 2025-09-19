'''
Tema: Introducción a la Documentación con Python
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora diferentes formas de documentar código en Python, incluyendo docstrings, comentarios y type hints, siguiendo las mejores prácticas para mejorar la legibilidad y mantenibilidad del código.
'''

# =============================================================================
# 1. INTRODUCCIÓN A LA DOCUMENTACIÓN EN PYTHON
# =============================================================================
print("=============================================================================")
print("1. INTRODUCCIÓN A LA DOCUMENTACIÓN EN PYTHON")
print("=============================================================================")

# Los comentarios son esenciales para explicar el "por qué" del código, no solo el "qué".
# Ayudan a otros desarrolladores (y a tu yo futuro) a entender la lógica detrás de las implementaciones.

print("\n--- Ejemplo de Comentarios Simples ---")
# Multiplica dos números y devuelve el resultado.
def multiplicar_simple(a, b):
    # Esta línea realiza la operación de multiplicación.
    return a * b

resultado_multiplicacion = multiplicar_simple(5, 3)
print(f"El resultado de multiplicar 5 y 3 es: {resultado_multiplicacion}")

print("\n--- Ejemplo de Comentarios de Varias Líneas ---")
# Se pueden usar múltiples líneas para comentarios más extensos.
# Por ejemplo, para describir un algoritmo complejo o una decisión de diseño.
# Es importante mantenerlos actualizados con el código.
def funcion_compleja():
    """
    Esta es una función de ejemplo que podría tener una lógica compleja.
    Aquí se explicarían los pasos principales, las suposiciones y los efectos secundarios.
    """
    print("Ejecutando una función con comentarios de varias líneas.")

funcion_compleja()

# =============================================================================
# 2. DOCSTRINGS: DOCUMENTACIÓN FORMAL DE MÓDULOS, CLASES Y FUNCIONES
# =============================================================================
print("\n\n=============================================================================")
print("2. DOCSTRINGS: DOCUMENTACIÓN FORMAL DE MÓDULOS, CLASES Y FUNCIONES")
print("=============================================================================")

# Los docstrings son cadenas literales que aparecen como la primera declaración en un módulo,
# función, clase o definición de método. Son accesibles a través del atributo __doc__ y por la función help().

print("\n--- 2.1 Docstrings de Funciones ---")
def sumar(a, b):
    """
    Suma dos números y devuelve su resultado.

    Args:
        a (int o float): El primer número a sumar.
        b (int o float): El segundo número a sumar.

    Returns:
        int o float: La suma de a y b.

    Raises:
        TypeError: Si los argumentos no son números.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ambos argumentos deben ser números.")
    return a + b

print(f"Docstring de la función 'sumar':\n{sumar.__doc__}")
print(f"Resultado de sumar 10 y 20: {sumar(10, 20)}")

try:
    sumar("a", 2)
except TypeError as e:
    print(f"Error esperado al sumar tipos incorrectos: {e}")

print("\n--- 2.2 Docstrings de Clases ---")
class Calculadora:
    """
    Una clase simple para realizar operaciones aritméticas básicas.

    Atributos:
        ninguno
    """
    def __init__(self):
        """Inicializa la calculadora."""
        print("Calculadora inicializada.")

    def restar(self, a, b):
        """
        Resta el segundo número del primero.

        Args:
            a (int o float): El número del que se restará.
            b (int o float): El número a restar.

        Returns:
            int o float: La diferencia entre a y b.
        """
        return a - b

print(f"Docstring de la clase 'Calculadora':\n{Calculadora.__doc__}")
print(f"Docstring del método 'restar':\n{Calculadora.restar.__doc__}")

mi_calculadora = Calculadora()
print(f"Resultado de restar 20 de 50: {mi_calculadora.restar(50, 20)}")

print("\n--- 2.3 Uso de help() para Docstrings ---")
print("Usando help() para la función 'sumar':")
help(sumar)

# =============================================================================
# 3. TYPE HINTS: MEJORANDO LA CLARIDAD CON ANOTACIONES DE TIPO
# =============================================================================
print("\n\n=============================================================================")
print("3. TYPE HINTS: MEJORANDO LA CLARIDAD CON ANOTACIONES DE TIPO")
print("=============================================================================")

# Los 'type hints' (sugerencias de tipo) son una característica de Python 3.5+
# que permite indicar los tipos esperados de los argumentos de una función y su valor de retorno.
# No son obligatorios y Python no los aplica en tiempo de ejecución, pero son útiles para:
# - Mejorar la legibilidad del código.
# - Facilitar la detección de errores por herramientas de análisis estático (linters, IDEs).
# - Servir como una forma de documentación.

print("\n--- 3.1 Type Hints Básicos en Funciones ---")
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"Hola, {nombre}!"

def dividir(dividendo: float, divisor: float) -> float:
    """Divide dos números flotantes."""
    if divisor == 0:
        raise ValueError("El divisor no puede ser cero.")
    return dividendo / divisor

print(f"Saludo: {saludar("Alan")}")
print(f"Resultado de dividir 10.0 entre 2.5: {dividir(10.0, 2.5)}")

try:
    dividir(10.0, 0.0)
except ValueError as e:
    print(f"Error esperado al dividir por cero: {e}")

print("\n--- 3.2 Type Hints con Tipos Compuestos (Listas, Diccionarios) ---")
from typing import List, Dict, Tuple, Union, Optional

def procesar_lista_numeros(numeros: List[int]) -> int:
    """Calcula la suma de una lista de enteros."""
    return sum(numeros)

def obtener_info_usuario(usuario_id: int) -> Dict[str, Union[str, int]]:
    """Devuelve información de un usuario como un diccionario."""
    # Simulación de una base de datos o API
    usuarios = {
        1: {"nombre": "Alice", "edad": 30},
        2: {"nombre": "Bob", "edad": 24}
    }
    return usuarios.get(usuario_id, {"error": "Usuario no encontrado"})

print(f"Suma de [1, 2, 3, 4]: {procesar_lista_numeros([1, 2, 3, 4])}")
print(f"Información del usuario 1: {obtener_info_usuario(1)}")
print(f"Información del usuario 3: {obtener_info_usuario(3)}")

print("\n--- 3.3 Type Hints con Optional y Union ---")
def buscar_elemento(lista: List[str], elemento: str) -> Optional[int]:
    """
    Busca un elemento en una lista y devuelve su índice.
    Retorna None si el elemento no se encuentra.
    """
    try:
        return lista.index(elemento)
    except ValueError:
        return None

def procesar_valor(valor: Union[str, int]) -> str:
    """Procesa un valor que puede ser string o entero."""
    if isinstance(valor, str):
        return f"Cadena procesada: {valor.upper()}"
    else:
        return f"Número procesado: {valor * 2}"

mi_lista = ["manzana", "banana", "cereza"]
print(f"Índice de 'banana': {buscar_elemento(mi_lista, "banana")}")
print(f"Índice de 'uva': {buscar_elemento(mi_lista, "uva")}")

print(f"Procesando 'hola': {procesar_valor("hola")}")
print(f"Procesando 10: {procesar_valor(10)}")

# =============================================================================
# 4. MANEJO DE ERRORES EDUCATIVO
# =============================================================================
print("\n\n=============================================================================")
print("4. MANEJO DE ERRORES EDUCATIVO")
print("=============================================================================")

# Un buen código no solo funciona, sino que también maneja gracefully los errores.
# Aquí se muestra cómo usar bloques try-except para capturar y gestionar excepciones.

print("\n--- 4.1 Captura de Errores Específicos ---")
def dividir_seguro(a: Union[int, float], b: Union[int, float]) -> Optional[float]:
    """
    Divide dos números, manejando la división por cero.
    Retorna None si ocurre un error.
    """
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("¡Error! No se puede dividir por cero. Por favor, proporcione un divisor diferente.")
        return None
    except TypeError:
        print("¡Error! Ambos argumentos deben ser números.")
        return None
    except Exception as e:
        # Captura cualquier otra excepción inesperada.
        print(f"Ocurrió un error inesperado: {e}")
        return None
    else:
        # El bloque 'else' se ejecuta si no hubo excepciones.
        print("División realizada con éxito.")
        return resultado
    finally:
        # El bloque 'finally' siempre se ejecuta, haya o no excepciones.
        print("Finalizando operación de división.")

print(f"Resultado de 10 / 2: {dividir_seguro(10, 2)}")
print(f"Resultado de 10 / 0: {dividir_seguro(10, 0)}")
print(f"Resultado de 'a' / 2: {dividir_seguro("a", 2)}")

print("\n--- 4.2 Lanzamiento de Excepciones Personalizadas ---")
class NumeroNegativoError(Exception):
    """Excepción personalizada para cuando un número es negativo."""
    def __init__(self, mensaje="El número no puede ser negativo."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)

def procesar_numero_positivo(numero: int) -> int:
    """
    Procesa un número, lanzando un error si es negativo.
    """
    if numero < 0:
        raise NumeroNegativoError(f"Se recibió un número negativo: {numero}")
    return numero * 10

try:
    print(f"Procesando 5: {procesar_numero_positivo(5)}")
    print(f"Procesando -3: {procesar_numero_positivo(-3)}") # Esto lanzará un error
except NumeroNegativoError as e:
    print(f"Error capturado: {e}")

# =============================================================================
# 5. FUNCIONALIDADES EXTRA: DECORADORES PARA DOCUMENTACIÓN Y VALIDACIÓN
# =============================================================================
print("\n\n=============================================================================")
print("5. FUNCIONALIDADES EXTRA: DECORADORES PARA DOCUMENTACIÓN Y VALIDACIÓN")
print("=============================================================================")

# Los decoradores son una forma avanzada de modificar o extender funciones o clases.
# Aquí, crearemos un decorador simple para añadir un registro de llamadas a funciones.

print("\n--- 5.1 Decorador para Registrar Llamadas a Funciones ---")
import functools

def log_llamadas(func):
    """
    Decorador que registra cada vez que una función es llamada,
    incluyendo sus argumentos y el resultado.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"DEBUG: Llamando a '{func.__name__}' con args={args}, kwargs={kwargs}")
        resultado = func(*args, **kwargs)
        print(f"DEBUG: '{func.__name__}' devolvió {resultado}")
        return resultado
    return wrapper

@log_llamadas
def potencia(base: int, exponente: int) -> int:
    """Calcula la potencia de un número."""
    return base ** exponente

@log_llamadas
def saludar_personalizado(nombre: str, mensaje: str = "Hola") -> str:
    """Saluda a una persona con un mensaje personalizado."""
    return f"{mensaje}, {nombre}!"

print(f"Resultado de 2^3: {potencia(2, 3)}")
print(f"Saludo personalizado: {saludar_personalizado("Mundo", mensaje="Saludos")}")

print("\n--- 5.2 Decorador para Validar Argumentos (Ejemplo Simple) ---")
def validar_argumentos(tipo_esperado: type):
    """
    Decorador que valida que el primer argumento de una función
    sea del tipo especificado.
    """
    def decorador(func):
        @functools.wraps(func)
        def wrapper(arg, *args, **kwargs):
            if not isinstance(arg, tipo_esperado):
                raise TypeError(f"El primer argumento debe ser de tipo {tipo_esperado.__name__}, pero se recibió {type(arg).__name__}")
            return func(arg, *args, **kwargs)
        return wrapper
    return decorador

@validar_argumentos(str)
def procesar_cadena(cadena: str) -> str:
    """Convierte una cadena a mayúsculas."""
    return cadena.upper()

@validar_argumentos(int)
def procesar_entero(numero: int) -> int:
    """Multiplica un entero por 10."""
    return numero * 10

try:
    print(f"Cadena procesada: {procesar_cadena("ejemplo")}")
    print(f"Cadena procesada (error): {procesar_cadena(123)}") # Esto lanzará un error
except TypeError as e:
    print(f"Error de validación: {e}")

try:
    print(f"Entero procesado: {procesar_entero(5)}")
    print(f"Entero procesado (error): {procesar_entero("cinco")}") # Esto lanzará un error
except TypeError as e:
    print(f"Error de validación: {e}")

print("\n=============================================================================")
print("FIN DEL SCRIPT")
print("=============================================================================")

