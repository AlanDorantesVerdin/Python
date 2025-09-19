
"""Guía de importación y uso de módulos con Python

Este script explora las diferentes formas de importar y utilizar módulos en Python,
desde las importaciones básicas hasta técnicas más avanzadas como los alias y la
carga condicional. Incluye ejemplos prácticos y explicaciones detalladas para
facilitar el aprendizaje.

Autor: Alan
Fecha: 2025-09-18
"""

# =============================================================================
# SECCIÓN 1: INTRODUCCIÓN A LOS MÓDULOS EN PYTHON
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 1: INTRODUCCIÓN A LOS MÓDULOS EN PYTHON".center(80))
print("="*80 + "\n")

print("¡Hola! En esta guía, aprenderemos sobre los módulos en Python.")
print("Un módulo es simplemente un archivo Python (.py) que contiene definiciones")
print("y declaraciones. Puedes pensar en ellos como cajas de herramientas que")
print("contienen funciones, clases y variables que puedes reutilizar en tus propios programas.")
print("Esto nos ayuda a organizar nuestro código y a evitar escribir lo mismo una y otra vez.")

# =============================================================================
# SECCIÓN 2: IMPORTACIÓN BÁSICA DE MÓDULOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 2: IMPORTACIÓN BÁSICA DE MÓDULOS".center(80))
print("="*80 + "\n")

print("### 2.1 Importando un módulo completo: `import modulo` ###")
print("La forma más común de importar un módulo es usando la palabra clave `import`.")
print("Esto hace que todas las funciones y variables del módulo estén disponibles,")
print("pero debes prefijarlas con el nombre del módulo.")

# Comentario educativo: Importamos el módulo 'random' para generar números aleatorios.
# Es una buena práctica importar los módulos al principio del script.
import random

print("\n>>> import random")
print("Ahora, podemos usar funciones como `random.randint()`.")

# Comentario educativo: random.randint(a, b) genera un entero aleatorio N tal que a <= N <= b.
numero_aleatorio = random.randint(1, 100)
print(f"Número aleatorio generado usando random.randint(1, 100): {numero_aleatorio}")

print("\n### 2.2 Explorando el contenido de un módulo con `dir()` ###")
print("La función `dir()` es muy útil para ver qué nombres (funciones, clases, variables)")
print("están definidos dentro de un módulo o en el ámbito actual.")

print("\n>>> print(dir(random))")
# Comentario educativo: dir(random) nos mostrará una lista de todo lo que el módulo 'random' ofrece.
print(f"Elementos disponibles en el módulo 'random': {dir(random)[:5]}... (mostrando los primeros 5)")

print("\n>>> print(dir())")
# Comentario educativo: dir() sin argumentos muestra los nombres en el ámbito global actual.
# Observa cómo 'random' ahora es uno de los nombres disponibles.
print(f"Elementos disponibles en el ámbito global después de importar 'random': {dir()[-5:]}... (mostrando los últimos 5)")

# =============================================================================
# SECCIÓN 3: IMPORTACIÓN SELECTIVA DE ELEMENTOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 3: IMPORTACIÓN SELECTIVA DE ELEMENTOS".center(80))
print("="*80 + "\n")

print("### 3.1 Importando funciones específicas: `from modulo import funcion` ###")
print("Si solo necesitas una o unas pocas funciones de un módulo, puedes importarlas")
print("directamente. Esto evita tener que prefijar el nombre del módulo cada vez.")

# Comentario educativo: Importamos solo 'randint' del módulo 'random'.
# Después de esto, podemos usar 'randint' directamente.
from random import randint

print("\n>>> from random import randint")
print("Ahora, podemos usar `randint()` directamente sin `random.`.")

numero_directo = randint(100, 200)
print(f"Número aleatorio generado usando randint(100, 200) directamente: {numero_directo}")

print("\n>>> print(dir())")
# Comentario educativo: Observa que 'randint' ahora está en el ámbito global,
# pero 'random' como módulo completo no lo está (a menos que lo hayamos importado antes).
print(f"Elementos disponibles en el ámbito global después de 'from random import randint': {dir()[-5:]}... (mostrando los últimos 5)")

print("\n### 3.2 Importando múltiples elementos: `from modulo import elem1, elem2` ###")
print("Puedes importar varios elementos a la vez separándolos con comas.")

from random import choice, shuffle

print("\n>>> from random import choice, shuffle")
lista_ejemplo = ["manzana", "banana", "cereza", "dátil"]
print(f"Lista original: {lista_ejemplo}")

# Comentario educativo: choice() selecciona un elemento aleatorio de una secuencia.
fruta_elegida = choice(lista_ejemplo)
print(f"Fruta elegida aleatoriamente con choice(): {fruta_elegida}")

# Comentario educativo: shuffle() mezcla los elementos de una lista in-place (modifica la lista original).
shuffle(lista_ejemplo)
print(f"Lista mezclada con shuffle(): {lista_ejemplo}")

# =============================================================================
# SECCIÓN 4: ALIAS PARA MÓDULOS Y ELEMENTOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 4: ALIAS PARA MÓDULOS Y ELEMENTOS".center(80))
print("="*80 + "\n")

print("### 4.1 Alias para módulos: `import modulo as alias` ###")
print("A veces, los nombres de los módulos son largos o pueden entrar en conflicto.")
print("Podemos usar `as` para darles un alias (un nombre más corto o diferente).")

# Comentario educativo: 'numpy' es un módulo común para computación numérica.
# Se suele importar con el alias 'np' por convención.
try:
    import numpy as np
    print("\n>>> import numpy as np")
    array_ejemplo = np.array([1, 2, 3, 4, 5])
    print(f"Array creado con np.array(): {array_ejemplo}")
    print(f"Suma de los elementos del array: {np.sum(array_ejemplo)}")
except ImportError:
    print("\nAdvertencia: El módulo 'numpy' no está instalado. Ejecuta 'pip install numpy' para probar este ejemplo.")
    print("Continuando sin numpy...")

print("\n### 4.2 Alias para elementos: `from modulo import elemento as alias` ###")
print("También podemos dar alias a funciones o clases específicas que importamos.")

from random import randint as r_int

print("\n>>> from random import randint as r_int")
numero_con_alias = r_int(200, 300)
print(f"Número aleatorio generado con el alias r_int(200, 300): {numero_con_alias}")

# =============================================================================
# SECCIÓN 5: CONSIDERACIONES AVANZADAS Y BUENAS PRÁCTICAS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 5: CONSIDERACIONES AVANZADAS Y BUENAS PRÁCTICAS".center(80))
print("="*80 + "\n")

print("### 5.1 Evitar `from modulo import *` (Importación de todo) ###")
print("Aunque `from modulo import *` puede parecer conveniente, generalmente se")
print("considera una mala práctica. ¿Por qué?")
print("1. Puede sobrescribir nombres existentes en tu código sin que te des cuenta.")
print("2. Dificulta saber de dónde viene una función o variable, reduciendo la legibilidad.")
print("3. Puede importar más de lo necesario, aumentando el uso de memoria.")

print("\nEjemplo de conflicto de nombres (¡No recomendado!):")
# Definimos una variable 'pi' en nuestro script
pi = 3.14159
print(f"Nuestro valor de pi: {pi}")

# Si luego importamos todo de 'math', que también tiene 'pi':
# from math import *
# print(f"Valor de pi después de 'from math import *': {pi}") # ¡Este sería el pi de math!

print("Para evitar esto, es mejor importar el módulo completo (`import math`) o")
print("solo los elementos que necesitas (`from math import pi`).")

import math
print(f"Valor de pi de math.pi: {math.pi}")

print("\n### 5.2 Importaciones dentro de funciones (Uso condicional) ###")
print("Generalmente, las importaciones se hacen al principio del archivo.")
print("Sin embargo, a veces puede ser útil importar un módulo dentro de una función")
print("si solo se usa en esa función y no siempre es necesario cargarlo.")

def generar_uuid_si_necesario():
    print("\nGenerando un UUID solo si se llama a esta función...")
    try:
        import uuid # Importación local
        identificador = uuid.uuid4()
        print(f"UUID generado: {identificador}")
    except ImportError:
        print("Error: El módulo 'uuid' no está instalado. No se pudo generar el UUID.")

print("\nLlamando a la función que importa 'uuid' internamente:")
generar_uuid_si_necesario()
print("\nEl módulo 'uuid' solo se carga cuando la función es ejecutada.")

print("\n### 5.3 Manejo de errores en importaciones ###")
print("Es posible que un módulo no esté disponible (por ejemplo, si no está instalado).")
print("Podemos usar `try-except ImportError` para manejar estas situaciones de forma elegante.")

try:
    import modulo_inexistente
    print("¡Esto no debería imprimirse!")
except ImportError:
    print("\nError esperado: No se pudo importar 'modulo_inexistente'.")
    print("Esto es útil para proporcionar mensajes de error amigables o")
    print("para ofrecer funcionalidades alternativas si un módulo no está presente.")

# =============================================================================
# SECCIÓN 6: CREANDO Y USANDO TUS PROPIOS MÓDULOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 6: CREANDO Y USANDO TUS PROPIOS MÓDULOS".center(80))
print("="*80 + "\n")

print("### 6.1 Concepto de módulo propio ###")
print("Cualquier archivo `.py` que escribas puede ser un módulo.")
print("Simplemente guárdalo y podrás importarlo en otros scripts en el mismo directorio")
print("o en un directorio que esté en el `PYTHONPATH`.")

print("\nVamos a simular la creación de un módulo simple llamado `mi_modulo.py`.")

# Crear un archivo de módulo de ejemplo
modulo_contenido = """
# mi_modulo.py
def saludar(nombre):
    return f"¡Hola, {nombre} desde mi_modulo!"

def despedir(nombre):
    return f"¡Adiós, {nombre}! Vuelve pronto."

VERSION = "1.0"
"""

# Escribir el contenido en un archivo temporal
with open("mi_modulo.py", "w") as f:
    f.write(modulo_contenido)
print("Archivo 'mi_modulo.py' creado con éxito.")

print("\n### 6.2 Importando y usando tu módulo propio ###")
print("Ahora que 'mi_modulo.py' existe en el mismo directorio, podemos importarlo.")

import mi_modulo

print("\n>>> import mi_modulo")
print(f"Saludo desde mi_modulo: {mi_modulo.saludar('Alan')}")
print(f"Despedida desde mi_modulo: {mi_modulo.despedir('Usuario')}")
print(f"Versión de mi_modulo: {mi_modulo.VERSION}")

# Limpiar el archivo de módulo de ejemplo
import os
os.remove("mi_modulo.py")
print("\nArchivo 'mi_modulo.py' eliminado.")

# =============================================================================
# SECCIÓN 7: RESUMEN Y PRÓXIMOS PASOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 7: RESUMEN Y PRÓXIMOS PASOS".center(80))
print("="*80 + "\n")

print("Hemos cubierto las bases de la importación de módulos en Python:")
print("- `import modulo`: Importa el módulo completo.")
print("- `from modulo import elemento`: Importa elementos específicos.")
print("- `import modulo as alias`: Usa un alias para el módulo.")
print("- `from modulo import elemento as alias`: Usa un alias para un elemento.")
print("También discutimos buenas prácticas como evitar `import *` y el manejo de errores.")

print("\n¡Sigue practicando y explorando la vasta biblioteca estándar de Python!")
print("Cada módulo es una nueva herramienta para tu caja de herramientas de programación.")

print("\n" + "="*80)
print("FIN DE LA GUÍA".center(80))
print("="*80 + "\n")

