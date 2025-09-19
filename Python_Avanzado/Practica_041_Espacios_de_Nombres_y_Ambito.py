
"""
Guía Completa de Espacios de Nombres y Ámbito en Python

Este script explora en detalle los conceptos de espacios de nombres (namespaces) y ámbito (scope) en Python.
Comprender cómo Python gestiona los nombres de las variables y funciones es fundamental para escribir código robusto y sin errores.

Autor: Alan
Fecha: 2025-09-18
"""

# =============================================================================
# 1. INTRODUCCIÓN A LOS ESPACIOS DE NOMBRES Y ÁMBITO
# =============================================================================

print("\n=== 1. INTRODUCCIÓN A LOS ESPACIOS DE NOMBRES Y ÁMBITO ===\n")

# Un espacio de nombres es un mapeo de nombres a objetos. La mayoría de los espacios de nombres se implementan como diccionarios de Python.
# Ejemplos de espacios de nombres:
# - El conjunto de nombres incorporados (built-in names).
# - Los nombres globales en un módulo.
# - Los nombres locales en una función.

# El ámbito es la región de un programa donde un espacio de nombres es directamente accesible.
# Python sigue la regla LEGB (Local, Enclosed, Global, Built-in) para resolver nombres.

print("Conceptos clave: Espacio de Nombres (Namespace) y Ámbito (Scope).")
print("Un Namespace es un mapeo de nombres a objetos. Un Scope es la región donde un nombre es accesible.\n")

# =============================================================================
# 2. ÁMBITO LOCAL (L - LOCAL)
# =============================================================================

print("\n=== 2. ÁMBITO LOCAL (L - LOCAL) ===\n")

print("**Ejemplo 2.1: Variable local dentro de una función**")
def imprimir_nombre_local():
    # 'nombre' es una variable local, solo existe dentro de esta función.
    nombre = "Programación Fácil"
    print(f"Dentro de la función (local): {nombre}")

imprimir_nombre_local()

# Intentar acceder a 'nombre' fuera de la función resultará en un error.
try:
    print(f"Fuera de la función: {nombre}")
except NameError as e:
    print(f"Error esperado: {e}. La variable 'nombre' no está definida en este ámbito.\n")

print("**Ejemplo 2.2: Usando locals() para ver el espacio de nombres local**")
def mostrar_variables_locales():
    a = 10
    b = "Hola"
    c = 10.56
    print(f"Variables locales dentro de la función: {locals()}\n")

mostrar_variables_locales()

# =============================================================================
# 3. ÁMBITO ENCAPSULADO (E - ENCLOSED/NONLOCAL)
# =============================================================================

print("\n=== 3. ÁMBITO ENCAPSULADO (E - ENCLOSED/NONLOCAL) ===\n")

print("**Ejemplo 3.1: Acceso a variable de ámbito encerrado**")
def funcion_externa():
    mensaje = "Hola desde la función externa"

    def funcion_interna():
        # 'mensaje' no es local a funcion_interna, pero está en su ámbito encerrado.
        print(f"Dentro de la función interna: {mensaje}")

    funcion_interna()
    print(f"Dentro de la función externa: {mensaje}\n")

funcion_externa()

print("**Ejemplo 3.2: Modificando una variable de ámbito encerrado con 'nonlocal'**")
def contador_externo():
    cuenta = 0

    def incrementar():
        nonlocal cuenta # Declara que 'cuenta' no es local, sino del ámbito encerrado.
        cuenta += 1
        print(f"Contador incrementado a: {cuenta}")

    incrementar()
    incrementar()
    print(f"Valor final del contador en función externa: {cuenta}\n")

contador_externo()

print("**Ejemplo 3.3: Error al intentar modificar sin 'nonlocal'**")
def funcion_con_error():
    valor = 5

    def modificar_valor():
        # Esto crearía una nueva variable local 'valor' en lugar de modificar la externa.
        # Para modificar la externa, necesitaríamos 'nonlocal valor'.
        valor = 10 # Esto es una nueva variable local 'valor'
        print(f"Dentro de modificar_valor (local): {valor}")

    modificar_valor()
    print(f"Fuera de modificar_valor (externa): {valor}\n")

funcion_con_error()

print("**Ejemplo 3.4: Error 'no binding for nonlocal'**")
def funcion_nonlocal_error():
    a = 10
    try:
        def funcion_interna_error():
            nonlocal b # 'b' no existe en el ámbito encerrado.
            b = 100
        funcion_interna_error()
    except SyntaxError as e:
        print(f"Error esperado: {e}. 'nonlocal' requiere que la variable exista en un ámbito encerrado.\n")

funcion_nonlocal_error()

# =============================================================================
# 4. ÁMBITO GLOBAL (G - GLOBAL)
# =============================================================================

print("\n=== 4. ÁMBITO GLOBAL (G - GLOBAL) ===\n")

# Las variables definidas directamente en el nivel superior de un script o módulo son globales.

print("**Ejemplo 4.1: Acceso a variable global**")
variable_global = "Soy una variable global"

def acceder_global():
    print(f"Dentro de la función (acceso global): {variable_global}")

acceder_global()
print(f"Fuera de la función (acceso global): {variable_global}\n")

print("**Ejemplo 4.2: Modificando una variable global con 'global'**")
contador_global = 0

def incrementar_global():
    global contador_global # Declara que estamos usando la variable global 'contador_global'.
    contador_global += 1
    print(f"Contador global incrementado a: {contador_global}")

incrementar_global()
incrementar_global()
print(f"Valor final del contador global: {contador_global}\n")

print("**Ejemplo 4.3: Usando globals() para ver el espacio de nombres global**")
# globals() devuelve un diccionario que representa el espacio de nombres del módulo actual.
print("Algunas entradas del espacio de nombres global (abreviado):\n")
for key, value in list(globals().items())[:5]: # Mostrar solo las primeras 5 para brevedad
    print(f"  {key}: {type(value)}")
print("  ...")

# =============================================================================
# 5. ÁMBITO INCORPORADO (B - BUILT-IN)
# =============================================================================

print("\n=== 5. ÁMBITO INCORPORADO (B - BUILT-IN) ===\n")

# El ámbito incorporado contiene todos los nombres predefinidos en Python (ej. print, len, int, str).

print("**Ejemplo 5.1: Acceso a funciones built-in**")
print(f"La longitud de 'Python' es: {len('Python')}")
print(f"El tipo de 10 es: {type(10)}\n")

print("**Ejemplo 5.2: Usando __builtins__.__dict__ para ver el espacio de nombres built-in**")
# __builtins__.__dict__ es un diccionario que contiene todos los nombres built-in.
print("Algunas entradas del espacio de nombres built-in (abreviado):\n")
for key, value in list(__builtins__.__dict__.items())[:5]: # Mostrar solo las primeras 5 para brevedad
    print(f"  {key}: {type(value)}")
print("  ...")

# =============================================================================
# 6. REGLA LEGB EN ACCIÓN
# =============================================================================

print("\n=== 6. REGLA LEGB EN ACCIÓN ===\n")

print("**Ejemplo 6.1: Resolución de nombres siguiendo LEGB**")
x = "global"

def funcion_exterior():
    x = "encerrado"

    def funcion_interior():
        x = "local"
        print(f"Dentro de funcion_interior: {x}") # Busca en Local

    funcion_interior()
    print(f"Dentro de funcion_exterior: {x}") # Busca en Encerrado

funcion_exterior()
print(f"En el ámbito global: {x}\n") # Busca en Global

print("**Ejemplo 6.2: Cuando una variable no se encuentra en LEGB**")
def funcion_desconocida():
    try:
        print(variable_inexistente)
    except NameError as e:
        print(f"Error esperado: {e}. La variable no se encontró en ningún ámbito LEGB.\n")

funcion_desconocida()

# =============================================================================
# 7. ESPACIOS DE NOMBRES DE CLASES Y OBJETOS
# =============================================================================

print("\n=== 7. ESPACIOS DE NOMBRES DE CLASES Y OBJETOS ===\n")

print("**Ejemplo 7.1: Atributos de clase y de instancia**")
class Usuario:
    # Atributo de clase, compartido por todas las instancias
    tipo_usuario = "Estándar"

    def __init__(self, nombre, edad):
        # Atributos de instancia, únicos para cada objeto
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Tipo: {Usuario.tipo_usuario}")

usuario1 = Usuario("Alice", 30)
usuario2 = Usuario("Bob", 24)

usuario1.mostrar_info()
usuario2.mostrar_info()

print(f"Tipo de usuario de la clase: {Usuario.tipo_usuario}")
print(f"Tipo de usuario de usuario1: {usuario1.tipo_usuario}\n") # Acceso a atributo de clase a través de instancia

print("**Ejemplo 7.2: Usando vars() para ver el espacio de nombres de objetos**")
# vars() en una clase muestra sus atributos de clase y métodos.
print(f"Espacio de nombres de la clase Usuario (abreviado):\n")
for key, value in list(vars(Usuario).items())[:5]:
    print(f"  {key}: {type(value)}")
print("  ...")

# vars() en una instancia muestra sus atributos de instancia.
print(f"Espacio de nombres de usuario1: {vars(usuario1)}")
print(f"Espacio de nombres de usuario2: {vars(usuario2)}\n")

# =============================================================================
# 8. ESPACIOS DE NOMBRES DE MÓDULOS
# =============================================================================

print("\n=== 8. ESPACIOS DE NOMBRES DE MÓDULOS ===\n")

print("**Ejemplo 8.1: Importando un módulo y accediendo a su espacio de nombres**")
import math

# El módulo 'math' tiene su propio espacio de nombres.
print(f"Accediendo a 'pi' del módulo math: {math.pi}")
print(f"Accediendo a 'sqrt' del módulo math: {math.sqrt(16)}\n")

print("**Ejemplo 8.2: Usando dir() para inspeccionar espacios de nombres**")
# dir() sin argumentos muestra los nombres en el ámbito actual.
print("Nombres en el ámbito actual (abreviado):\n")
for name in list(dir())[:10]:
    print(f"  {name}")
print("  ...")

# dir() con un módulo muestra los nombres definidos en ese módulo.
print("Nombres en el módulo 'math' (abreviado):\n")
for name in list(dir(math))[:10]:
    print(f"  {name}")
print("  ...")

# =============================================================================
# 9. FUNCIONALIDADES EXTRA Y CONSIDERACIONES AVANZADAS
# =============================================================================

print("\n=== 9. FUNCIONALIDADES EXTRA Y CONSIDERACIONES AVANZADAS ===\n")

print("**Ejemplo 9.1: Cierre (Closures) y ámbito encerrado**")
def crear_multiplicador(factor):
    def multiplicador(numero):
        # 'factor' es una variable de ámbito encerrado (closure).
        return numero * factor
    return multiplicador

duplicar = crear_multiplicador(2)
triplicar = crear_multiplicador(3)

print(f"Duplicar 5: {duplicar(5)}")
print(f"Triplicar 5: {triplicar(5)}\n")

print("**Ejemplo 9.2: Decoradores y manipulación de ámbito**")
# Los decoradores son funciones que toman otra función como argumento y extienden o modifican su comportamiento.
# Internamente, hacen uso de los cierres y el ámbito.

def mi_decorador(func):
    def envoltura(*args, **kwargs):
        print("Algo antes de llamar a la función.")
        resultado = func(*args, **kwargs)
        print("Algo después de llamar a la función.\n")
        return resultado
    return envoltura

@mi_decorador
def saludar(nombre):
    print(f"Hola, {nombre}!")

saludar("Alan")

print("**Ejemplo 9.3: Cuidado con las variables mutables en ámbitos encerrados**")
def añadir_elemento(elemento, lista=[]):
    # ¡Cuidado! La lista por defecto se crea una sola vez cuando la función se define.
    # Esto puede llevar a comportamientos inesperados.
    lista.append(elemento)
    return lista

print(f"Lista 1: {añadir_elemento(1)}")
print(f"Lista 2: {añadir_elemento(2)}")
print(f"Lista 3: {añadir_elemento(3, ['a', 'b'])}")
print(f"Lista 4 (inesperado): {añadir_elemento(4)}\n")

print("**Solución recomendada para argumentos mutables por defecto**")
def añadir_elemento_seguro(elemento, lista=None):
    if lista is None:
        lista = []
    lista.append(elemento)
    return lista

print(f"Lista segura 1: {añadir_elemento_seguro(1)}")
print(f"Lista segura 2: {añadir_elemento_seguro(2)}")
print(f"Lista segura 3: {añadir_elemento_seguro(3, ['x', 'y'])}")
print(f"Lista segura 4: {añadir_elemento_seguro(4)}\n")

print("**Ejemplo 9.4: Comprehensions y su propio ámbito**")
# Las list comprehensions, dict comprehensions y set comprehensions tienen su propio ámbito local.

x_comp = 'global_comp'
lista_comp = [x_comp for x_comp in range(3)]
print(f"Valor de x_comp después de list comprehension: {x_comp}") # Sigue siendo 'global_comp'
print(f"Lista generada: {lista_comp}\n")

print("**Ejemplo 9.5: Uso de 'dir()' y 'vars()' para depuración**")
# Estas funciones son muy útiles para entender qué nombres están disponibles en un ámbito dado.

def depurar_ambito():
    var_a = 1
    var_b = "test"
    print("\n--- Depuración de Ámbito ---")
    print(f"Variables locales en depurar_ambito: {list(locals().keys())}")
    print(f"Variables globales (algunas): {list(globals().keys())[:5]}...")
    print("----------------------------\n")

depurar_ambito()

print("\n¡Script completado! Espero que esta guía detallada sobre espacios de nombres y ámbito en Python haya sido de gran utilidad.\n")

