'''
Guía Completa de Uso de Paquetes en Python

Este script proporciona una guía exhaustiva sobre cómo trabajar con paquetes y módulos en Python.
Cubre desde la importación básica de módulos hasta conceptos avanzados como la inicialización
de paquetes y el manejo del atributo `__name__`.

Autor: Alan
Fecha: 2025-09-18
'''

# =============================================================================
# SECCIÓN 1: INTRODUCCIÓN A MÓDULOS Y PAQUETES
# =============================================================================

print("=============================================================================")
print("SECCIÓN 1: INTRODUCCIÓN A MÓDULOS Y PAQUETES")
print("=============================================================================")
print("\n")

# Comentario educativo: En Python, un módulo es simplemente un archivo .py que contiene
# definiciones y declaraciones de Python. Los módulos permiten organizar el código
# de manera lógica y reutilizable. Un paquete es una colección de módulos.

# Para este ejemplo, asumiremos la existencia de los siguientes archivos:
# - modulo1.py
# - modulo2.py
# (Estos archivos deberían contener funciones como `descripcion()` y `suma()`)

# =============================================================================
# SECCIÓN 2: IMPORTACIÓN BÁSICA DE MÓDULOS
# =============================================================================

print("=============================================================================")
print("SECCIÓN 2: IMPORTACIÓN BÁSICA DE MÓDULOS")
print("=============================================================================")
print("\n")

# Comentario educativo: La forma más sencilla de usar un módulo es importarlo
# completamente. Esto hace que todas sus funciones, clases y variables estén
# disponibles a través del nombre del módulo.

try:
    import modulo1
    print(">>> import modulo1")
    print("Comentario: Se ha importado el módulo 
