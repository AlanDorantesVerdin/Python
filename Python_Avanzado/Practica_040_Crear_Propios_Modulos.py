"""
Tema: Creación y Uso de Módulos en Python
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script demuestra cómo crear y utilizar módulos personalizados en Python para organizar y reutilizar código de manera eficiente. Se exploran conceptos básicos de importación y se muestra cómo manejar posibles errores.
"""

# =============================================================================
# 1. INTRODUCCIÓN A LOS MÓDULOS EN PYTHON
# =============================================================================
# Un módulo en Python es simplemente un archivo .py que contiene definiciones de Python
# y declaraciones. La idea principal es agrupar código relacionado en un archivo
# para hacerlo más organizado y reutilizable.

print("=============================================================================")
print("1. INTRODUCCIÓN A LOS MÓDULOS EN PYTHON")
print("=============================================================================")
print("Los módulos nos permiten organizar nuestro código y reutilizarlo.")
print("Imagina que tienes un conjunto de funciones matemáticas. En lugar de escribirlas")
print("en cada script, puedes ponerlas en un módulo y simplemente importarlas.")
print("\n")

# =============================================================================
# 2. CREACIÓN DE UN MÓDULO SIMPLE: "suma.py"
# =============================================================================
# Para este ejemplo, vamos a simular la creación de un módulo llamado "suma.py"
# que contendrá una función básica para sumar dos números.
# (En un escenario real, este código estaría en un archivo separado llamado suma.py)

print("=============================================================================")
print("2. CREACIÓN DE UN MÓDULO SIMPLE: 

"suma.py"")
print("=============================================================================")

# --- Contenido simulado de 'suma.py' ---
def sumar(a, b):
    """Esta función suma dos números y devuelve el resultado."""
    print(f"[Dentro de suma.py] Realizando la suma de {a} y {b}...")
    return a + b

print("Hemos definido una función 'sumar' que estaría en nuestro módulo 'suma.py'.")
print("\n")

# =============================================================================
# 3. IMPORTACIÓN Y USO BÁSICO DE UN MÓDULO
# =============================================================================
# Una vez que tenemos nuestro módulo (en este caso, simulado), podemos importarlo
# en otro script de Python para usar sus funcionalidades.

print("=============================================================================")
print("3. IMPORTACIÓN Y USO BÁSICO DE UN MÓDULO")
print("=============================================================================")

# Para demostrar la importación, vamos a crear un archivo temporal 'suma.py'
# y luego lo importaremos. Esto simula el escenario real.

print("Creando un archivo temporal 'suma.py' para la demostración...")

# Usamos un bloque try-except para manejar la creación del archivo
try:
    with open("suma.py", "w") as f:
        f.write("""def sumar(a, b):
    # Esta es la función sumar dentro de nuestro módulo 'suma.py'
    return a + b
""")
    print("Archivo 'suma.py' creado exitosamente.")

    # Se importa el módulo 'suma'
    # Es importante que el archivo 'suma.py' esté en el mismo directorio
    # o en una ruta accesible por Python.
    print("\nImportando el módulo 'suma'...")
    import suma
    print("Módulo 'suma' importado.")

    # Accedemos y utilizamos la función sumar() del módulo
    print("\nAccediendo a la función 'sumar' del módulo 'suma'...")
    num1 = 10
    num2 = 22
    resultado = suma.sumar(num1, num2)

    # Resultado en la consola con un print descriptivo
    print(f"El resultado de la suma de {num1} y {num2} usando suma.sumar() es: {resultado}")
    print(f"Tipo de resultado: {type(resultado)}")

except Exception as e:
    print(f"[ERROR] No se pudo crear o importar el módulo 'suma.py': {e}")
finally:
    # Limpieza: eliminamos el archivo temporal 'suma.py'
    import os
    if os.path.exists("suma.py"):
        os.remove("suma.py")
        print("\nArchivo 'suma.py' temporal eliminado.")

print("\n")

# =============================================================================
# 4. IMPORTACIÓN ESPECÍFICA DE FUNCIONES (from ... import ...)
# =============================================================================
# A veces, no queremos importar todo el módulo, sino solo funciones o variables
# específicas. Esto puede hacer el código más conciso.

print("=============================================================================")
print("4. IMPORTACIÓN ESPECÍFICA DE FUNCIONES (from ... import ...)")
print("=============================================================================")

print("Creando un archivo temporal 'resta.py' para la demostración...")
try:
    with open("resta.py", "w") as f:
        f.write("""def restar(a, b):
    # Esta es la función restar dentro de nuestro módulo 'resta.py'
    return a - b

def multiplicar(a, b):
    # Otra función en el mismo módulo
    return a * b
""")
    print("Archivo 'resta.py' creado exitosamente.")

    # Importamos solo la función 'restar' del módulo 'resta'
    print("\nImportando solo la función 'restar' del módulo 'resta'...")
    from resta import restar
    print("Función 'restar' importada.")

    # Ahora podemos usar 'restar' directamente sin el prefijo del módulo
    num1 = 50
    num2 = 15
    resultado_resta = restar(num1, num2)
    print(f"El resultado de la resta de {num1} y {num2} usando restar() es: {resultado_resta}")

    # Intentar usar 'multiplicar' directamente causaría un error, ya que no fue importada
    print("\nIntentando usar una función no importada (multiplicar)...")
    try:
        multiplicar(5, 5)
    except NameError as ne:
        print(f"[ERROR ESPERADO] {ne} - La función 'multiplicar' no fue importada directamente.")

except Exception as e:
    print(f"[ERROR] No se pudo crear o importar el módulo 'resta.py': {e}")
finally:
    # Limpieza: eliminamos el archivo temporal 'resta.py'
    import os
    if os.path.exists("resta.py"):
        os.remove("resta.py")
        print("\nArchivo 'resta.py' temporal eliminado.")

print("\n")

# =============================================================================
# 5. RENOMBRAR MÓDULOS O FUNCIONES AL IMPORTAR (as)
# =============================================================================
# Podemos usar la palabra clave 'as' para darle un alias a un módulo o función
# al momento de importarlo. Esto es útil para evitar conflictos de nombres
# o para usar nombres más cortos.

print("=============================================================================")
print("5. RENOMBRAR MÓDULOS O FUNCIONES AL IMPORTAR (as)")
print("=============================================================================")

print("Creando un archivo temporal 'operaciones.py' para la demostración...")
try:
    with open("operaciones.py", "w") as f:
        f.write("""def dividir(a, b):
    # Esta función realiza una división
    return a / b
""")
    print("Archivo 'operaciones.py' creado exitosamente.")

    # Importamos el módulo 'operaciones' como 'ops'
    print("\nImportando el módulo 'operaciones' como 'ops'...")
    import operaciones as ops
    print("Módulo 'operaciones' importado como 'ops'.")

    num_a = 100
    num_b = 4
    resultado_div = ops.dividir(num_a, num_b)
    print(f"El resultado de la división de {num_a} entre {num_b} usando ops.dividir() es: {resultado_div}")

    # Importamos la función 'dividir' como 'div'
    print("\nImportando la función 'dividir' como 'div'...")
    from operaciones import dividir as div
    print("Función 'dividir' importada como 'div'.")

    num_c = 75
    num_d = 3
    resultado_div_alias = div(num_c, num_d)
    print(f"El resultado de la división de {num_c} entre {num_d} usando div() es: {resultado_div_alias}")

except Exception as e:
    print(f"[ERROR] No se pudo crear o importar el módulo 'operaciones.py': {e}")
finally:
    # Limpieza: eliminamos el archivo temporal 'operaciones.py'
    import os
    if os.path.exists("operaciones.py"):
        os.remove("operaciones.py")
        print("\nArchivo 'operaciones.py' temporal eliminado.")

print("\n")

# =============================================================================
# 6. MANEJO DE ERRORES EDUCATIVO: ModuleNotFoundError
# =============================================================================
# Es común intentar importar un módulo que no existe o no está en la ruta de Python.
# Aquí mostramos cómo Python maneja esto y cómo podemos capturarlo.

print("=============================================================================")
print("6. MANEJO DE ERRORES EDUCATIVO: ModuleNotFoundError")
print("=============================================================================")

print("Intentando importar un módulo que no existe ('modulo_inexistente')...")
try:
    import modulo_inexistente
except ModuleNotFoundError as mnfe:
    print(f"[ERROR CAPTURADO] {mnfe}")
    print("Este error ocurre cuando Python no puede encontrar el módulo que intentas importar.")
    print("Asegúrate de que el nombre del módulo sea correcto y que el archivo .py esté")
    print("en el mismo directorio que tu script o en una de las rutas de Python (sys.path).")

print("\n")

# =============================================================================
# 7. FUNCIONALIDADES EXTRA: Recargar Módulos (reload)
# =============================================================================
# En desarrollo, a veces modificamos un módulo y queremos que los cambios se reflejen
# sin reiniciar el intérprete. 'importlib.reload' nos permite hacer esto.

print("=============================================================================")
print("7. FUNCIONALIDADES EXTRA: Recargar Módulos (reload)")
print("=============================================================================")

import importlib

print("Creando un archivo temporal 'config.py' para la demostración de recarga...")
try:
    with open("config.py", "w") as f:
        f.write("""VERSION = '1.0'
MENSAJE = 'Configuración inicial'
""")
    print("Archivo 'config.py' creado exitosamente con VERSION = '1.0'.")

    import config
    print(f"\nValor inicial de config.VERSION: {config.VERSION}")

    print("\nModificando 'config.py' para cambiar la versión a '2.0'...")
    with open("config.py", "w") as f:
        f.write("""VERSION = '2.0'
MENSAJE = 'Configuración actualizada'
""")
    print("Archivo 'config.py' modificado.")

    # Si intentamos acceder a config.VERSION ahora, seguirá siendo '1.0'
    print(f"Valor de config.VERSION ANTES de recargar: {config.VERSION} (sigue siendo el original)")

    print("\nRecargando el módulo 'config'...")
    importlib.reload(config)
    print("Módulo 'config' recargado.")

    print(f"Valor de config.VERSION DESPUÉS de recargar: {config.VERSION} (¡actualizado!)")
    print(f"Nuevo mensaje: {config.MENSAJE}")

except Exception as e:
    print(f"[ERROR] No se pudo demostrar la recarga del módulo 'config.py': {e}")
finally:
    # Limpieza: eliminamos el archivo temporal 'config.py'
    import os
    if os.path.exists("config.py"):
        os.remove("config.py")
        print("\nArchivo 'config.py' temporal eliminado.")

print("\n")

# =============================================================================
# 8. PROGRESIÓN LÓGICA: Paquetes (Concepto Avanzado)
# =============================================================================
# Los paquetes son una forma de organizar módulos relacionados en un directorio.
# Un paquete es simplemente un directorio que contiene un archivo especial llamado
# '__init__.py' (puede estar vacío) y otros módulos o subpaquetes.

print("=============================================================================")
print("8. PROGRESIÓN LÓGICA: Paquetes (Concepto Avanzado)")
print("=============================================================================")

print("Creando una estructura de paquete simulada: 'mi_paquete/calculos.py'...")
try:
    # Crear el directorio del paquete
    os.makedirs("mi_paquete", exist_ok=True)
    print("Directorio 'mi_paquete' creado.")

    # Crear el archivo __init__.py (esencial para que Python lo reconozca como paquete)
    with open("mi_paquete/__init__.py", "w") as f:
        f.write("# Este archivo hace que Python trate los directorios como paquetes.")
    print("Archivo 'mi_paquete/__init__.py' creado.")

    # Crear un módulo dentro del paquete
    with open("mi_paquete/calculos.py", "w") as f:
        f.write("""def potencia(base, exponente):
    # Calcula la potencia de un número
    return base ** exponente
""")
    print("Archivo 'mi_paquete/calculos.py' creado.")

    # Importar una función de un módulo dentro de un paquete
    print("\nImportando 'potencia' desde 'mi_paquete.calculos'...")
    from mi_paquete.calculos import potencia
    print("Función 'potencia' importada.")

    base_val = 2
    exp_val = 5
    resultado_potencia = potencia(base_val, exp_val)
    print(f"El resultado de {base_val} elevado a la {exp_val} es: {resultado_potencia}")

except Exception as e:
    print(f"[ERROR] No se pudo demostrar el uso de paquetes: {e}")
finally:
    # Limpieza: eliminamos el directorio del paquete y sus contenidos
    import shutil
    if os.path.exists("mi_paquete"):
        shutil.rmtree("mi_paquete")
        print("\nDirectorio 'mi_paquete' temporal eliminado.")

print("\n")
print("=============================================================================")
print("FIN DEL SCRIPT: Demostración de Módulos y Paquetes en Python")
print("=============================================================================")

