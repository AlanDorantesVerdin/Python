
"""
Tema: Polimorfismo para Clases de Python Explicado para Principiantes
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora el concepto de polimorfismo en Python, mostrando cómo diferentes clases pueden responder a la misma interfaz de método de maneras únicas. Se cubren ejemplos con herencia y con duck typing, progresando desde lo básico hasta consideraciones más avanzadas.
"""

print("-" * 70)
print("INICIO DEL SCRIPT: POLIMORFISMO EN PYTHON")
print("-" * 70)

# SECCIÓN 1: INTRODUCCIÓN AL POLIMORFISMO Y EL MÉTODO len()
print("\n" + "=" * 50)
print("SECCIÓN 1: INTRODUCCIÓN AL POLIMORFISMO Y EL MÉTODO len()")
print("=" * 50)

print("\nEl polimorfismo (del griego 'muchas formas') es un concepto fundamental en la programación orientada a objetos.")
print("Permite que objetos de diferentes clases sean tratados de manera uniforme si comparten una interfaz común.")
print("Un ejemplo sencillo y cotidiano en Python es la función `len()`.\n")

# Ejemplo 1.1: len() con una cadena de texto
titulo = "Python: el poder de los objetos."
print(f"1.1. Ejemplo con una cadena de texto: '{titulo}'")
print(f"   La longitud de la cadena es: {len(titulo)}")
print("   Explicación: `len()` sabe cómo calcular la longitud de un string.")

print("\n" + "-" * 30 + "\n")

# Ejemplo 1.2: len() con una tupla
numeros = (10, 50, 345, 43)
print(f"1.2. Ejemplo con una tupla: {numeros}")
print(f"   La longitud de la tupla es: {len(numeros)}")
print("   Explicación: `len()` sabe cómo calcular el número de elementos en una tupla.")

print("\n" + "-" * 30 + "\n")

# Ejemplo 1.3: len() con un diccionario
usuario = {
    "nombre" : "Enrique",
    "apellidos" : "Barros Fernández"
}
print(f"1.3. Ejemplo con un diccionario: {usuario}")
print(f"   El número de pares clave-valor en el diccionario es: {len(usuario)}")
print("   Explicación: `len()` sabe cómo calcular el número de elementos en un diccionario.")
print("\nConclusión de la Sección 1: `len()` es polimórfico porque funciona con diferentes tipos de datos (cadenas, tuplas, diccionarios) que implementan el método `__len__`.")

print("\n" + "=" * 50)
print("SECCIÓN 2: POLIMORFISMO BASADO EN HERENCIA")
print("=" * 50)

print("\nEl polimorfismo es muy común en la herencia, donde las clases hijas pueden sobrescribir métodos de la clase padre.")
print("Esto permite que un método con el mismo nombre se comporte de manera diferente según el objeto que lo invoca.\n")

# Definición de la clase base Animal
class Animal:
    """Clase base para representar un animal genérico."""
    def hablar(self):
        """Método que define el sonido genérico de un animal."""
        print("Soy un animal (sonido genérico).")

# Definición de la clase Perro que hereda de Animal
class Perro(Animal):
    """Clase para representar un perro, hereda de Animal."""
    def hablar(self):
        """Sobrescribe el método hablar para el sonido específico de un perro."""
        print("Woof! (sonido de perro).")

# Definición de la clase Gato que hereda de Animal
class Gato(Animal):
    """Clase para representar un gato, hereda de Animal."""
    def hablar(self):
        """Sobrescribe el método hablar para el sonido específico de un gato."""
        print("Meow! (sonido de gato).")

# Creación de instancias de las clases
animal_generico = Animal()
perro_instancia = Perro()
gato_instancia = Gato()

print("2.1. Invocación directa de métodos polimórficos:\n")
animal_generico.hablar() # Llama al método de Animal
perro_instancia.hablar() # Llama al método sobrescrito en Perro
gato_instancia.hablar()  # Llama al método sobrescrito en Gato
print("   Explicación: Cada objeto responde a `hablar()` de su propia manera definida.\n")

print("\n" + "-" * 30 + "\n")

# Función polimórfica que acepta cualquier objeto con un método 'hablar'
def dar_voz(objeto):
    """Función que invoca el método 'hablar' de cualquier objeto pasado como argumento."""
    print(f"   El objeto {type(objeto).__name__} dice: ", end="")
    objeto.hablar()

print("2.2. Invocación a través de una función polimórfica `dar_voz()`:\n")
dar_voz(animal_generico)
dar_voz(perro_instancia)
dar_voz(gato_instancia)
print("   Explicación: La función `dar_voz` no necesita saber el tipo exacto del objeto, solo que tiene un método `hablar()`.")
print("   Esto es la esencia del polimorfismo: tratar objetos de diferentes tipos de manera uniforme.\n")

print("\n" + "=" * 50)
print("SECCIÓN 3: POLIMORFISMO POR DUCK TYPING")
print("=" * 50)

print("\nPython es un lenguaje de tipado dinámico y utiliza un concepto llamado 'Duck Typing'.")
print("La frase 'Si camina como un pato y grazna como un pato, entonces es un pato' lo resume perfectamente.")
print("No importa la herencia, solo importa si el objeto tiene los métodos que necesitamos.\n")

# Clase Pato que no hereda de Animal pero tiene un método 'hablar'
class Pato:
    """Clase Pato, no relacionada con Animal, pero con método 'hablar'."""
    def hablar(self):
        """Método que define el sonido de un pato."""
        print("Quack! (sonido de pato).")

# Clase Persona que también tiene un método 'hablar'
class Persona:
    """Clase Persona con un método 'hablar' (conversar)."""
    def hablar(self):
        """Método que define la acción de hablar de una persona."""
        print("Hola, estoy conversando (sonido de persona).")

# Creación de instancias
pato_instancia = Pato()
persona_instancia = Persona()

print("3.1. Demostración de Duck Typing con la función `dar_voz()`:\n")
dar_voz(pato_instancia)
print("   Explicación: `dar_voz` funciona con `Pato` aunque no herede de `Animal`, porque `Pato` tiene un método `hablar()`.")
dar_voz(persona_instancia)
print("   Explicación: De igual manera, `Persona` funciona porque implementa `hablar()`.")
print("   Esto demuestra que en Python, la 'forma' (los métodos disponibles) es más importante que la 'herencia'.\n")

print("\n" + "=" * 50)
print("SECCIÓN 4: SOBRECARGA DE OPERADORES (UN TIPO DE POLIMORFISMO)")
print("=" * 50)

print("\nLa sobrecarga de operadores permite que los operadores estándar de Python (como +, -, *, etc.)")
print("tengan diferentes significados dependiendo de los tipos de datos con los que se usan.\n")

# Ejemplo 4.1: Sobrecarga implícita con el operador '+'
print("4.1. Operador '+' con diferentes tipos de datos:\n")
num1, num2 = 10, 20
print(f"   Suma de enteros: {num1} + {num2} = {num1 + num2}")

str1, str2 = "Hola", " Mundo"
print(f"   Concatenación de cadenas: '{str1}' + '{str2}' = '{str1 + str2}'")

list1, list2 = [1, 2], [3, 4]
print(f"   Concatenación de listas: {list1} + {list2} = {list1 + list2}")
print("   Explicación: El operador '+' se comporta de forma polimórfica según el tipo de operandos.\n")

print("\n" + "-" * 30 + "\n")

# Ejemplo 4.2: Sobrecarga de operadores en clases personalizadas
class Vector:
    """Clase Vector para demostrar sobrecarga de operadores."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Define el comportamiento del operador '+' para objetos Vector."""
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        """Define la representación en string del objeto Vector."""
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(5, 7)

print(f"4.2. Sobrecarga de '+' con objetos personalizados (Vectores):\n")
print(f"   Vector 1: {v1}")
print(f"   Vector 2: {v2}")
v3 = v1 + v2
print(f"   Suma de Vectores (v1 + v2): {v3}")
print("   Explicación: Hemos 'enseñado' al operador '+' cómo sumar dos objetos `Vector` definiendo el método `__add__`.")
print("   Esto es polimorfismo de operadores en acción.\n")

print("\n" + "=" * 50)
print("SECCIÓN 5: MANEJO DE ERRORES Y POLIMORFISMO")
print("=" * 50)

print("\nEs importante manejar errores cuando se trabaja con polimorfismo, especialmente con Duck Typing.")
print("Si un objeto no tiene el método esperado, Python lanzará un `AttributeError`.\n")

class Roca:
    """Clase Roca, que no tiene un método 'hablar'."""
    def __init__(self, nombre):
        self.nombre = nombre

    def rodar(self):
        print(f"{self.nombre} está rodando.")

roca_instancia = Roca("Piedra Grande")

print("5.1. Intentando usar `dar_voz()` con un objeto sin el método `hablar()`:\n")
try:
    dar_voz(roca_instancia)
except AttributeError as e:
    print(f"   ¡Error! {type(roca_instancia).__name__} no tiene el método 'hablar()'.")
    print(f"   Detalle del error: {e}")
    print("   Explicación: Capturamos el `AttributeError` para evitar que el programa falle inesperadamente.")
    print("   Esto demuestra la importancia de la validación o el manejo de excepciones en el polimorfismo.\n")

print("\n" + "=" * 50)
print("SECCIÓN 6: POLIMORFISMO CON MÉTODOS CON DIFERENTES PARÁMETROS (SOBRECARGA DE MÉTODOS SIMULADA)")
print("=" * 50)

print("\nPython no soporta la sobrecarga de métodos tradicional (múltiples métodos con el mismo nombre pero diferentes parámetros) como Java o C++.")
print("Sin embargo, podemos simular este comportamiento usando argumentos por defecto o `*args`/`**kwargs`.\n")

# Función con argumentos por defecto para simular sobrecarga
def multiplicacion(a, b, c=1, d=1):
    """Calcula el producto de 2, 3 o 4 números usando argumentos por defecto."""
    print(f"   Multiplicando {a}, {b}, {c}, {d}...")
    return a * b * c * d

print("6.1. Simulación de sobrecarga de métodos con argumentos por defecto:\n")
print(f"   Multiplicación de 2 números (45 * 34): {multiplicacion(45, 34)}")
print(f"   Multiplicación de 3 números (45 * 34 * 56): {multiplicacion(45, 34, 56)}")
print(f"   Multiplicación de 4 números (10 * 2 * 3 * 6): {multiplicacion(10, 2, 3, 6)}")
print("   Explicación: La misma función `multiplicacion` se comporta de manera diferente según el número de argumentos proporcionados, gracias a los valores por defecto.\n")

print("\n" + "=" * 50)
print("SECCIÓN 7: POLIMORFISMO CON CLASES ABSTRACTAS (AVANZADO)")
print("=" * 50)

print("\nPara asegurar que las clases hijas implementen ciertos métodos, podemos usar clases abstractas y métodos abstractos.")
print("Esto es útil para definir una interfaz común que todas las subclases deben seguir.\n")

from abc import ABC, abstractmethod

class Forma(ABC):
    """Clase abstracta base para formas geométricas."""
    @abstractmethod
    def area(self):
        """Método abstracto para calcular el área. Debe ser implementado por subclases."""
        pass

    @abstractmethod
    def perimetro(self):
        """Método abstracto para calcular el perímetro. Debe ser implementado por subclases."""
        pass

class Circulo(Forma):
    """Clase Circulo que hereda de Forma y debe implementar sus métodos abstractos."""
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        import math
        return math.pi * self.radio ** 2

    def perimetro(self):
        import math
        return 2 * math.pi * self.radio

class Rectangulo(Forma):
    """Clase Rectangulo que hereda de Forma y debe implementar sus métodos abstractos."""
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return 2 * (self.ancho + self.alto)

print("7.1. Creación y uso de objetos de clases abstractas:\n")
circulo = Circulo(5)
rectangulo = Rectangulo(4, 6)

formas = [circulo, rectangulo]

for forma in formas:
    print(f"   Objeto: {type(forma).__name__}")
    print(f"      Área: {forma.area():.2f}")
    print(f"      Perímetro: {forma.perimetro():.2f}\n")

print("   Explicación: Cada forma implementa `area()` y `perimetro()` de su propia manera, pero todas garantizan tener estos métodos gracias a la clase abstracta `Forma`.")
print("   Esto es polimorfismo con una interfaz explícitamente definida.\n")

print("\n" + "=" * 50)
print("SECCIÓN 8: RESUMEN Y CONCLUSIONES")
print("=" * 50)

print("\nEl polimorfismo es una herramienta poderosa en Python que permite escribir código más flexible, reutilizable y fácil de mantener.")
print("Hemos visto cómo se manifiesta a través de:\n")
print("   - **Funciones incorporadas** como `len()` que operan en múltiples tipos.")
print("   - **Herencia**, donde las subclases sobrescriben métodos de la superclase.")
print("   - **Duck Typing**, donde la presencia de métodos es más importante que el tipo explícito.")
print("   - **Sobrecarga de operadores**, para definir el comportamiento de operadores en clases personalizadas.")
print("   - **Simulación de sobrecarga de métodos** con argumentos por defecto.")
print("   - **Clases abstractas**, para forzar la implementación de una interfaz común.\n")
print("Dominar el polimorfismo es clave para escribir código Python idiomático y robusto.\n")

print("-" * 70)
print("FIN DEL SCRIPT: POLIMORFISMO EN PYTHON")
print("-" * 70)

