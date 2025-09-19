""" Practica 23: Introducción a la programación modular con Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. ¿Qué es la programación modular?
print("1. CONCEPTO DE PROGRAMACIÓN MODULAR")

# La programación modular es una técnica que divide un programa en módulos separados
# Cada módulo tiene una función específica y puede reutilizarse
print("La programación modular divide el código en partes más pequeñas y manejables")
print("Cada módulo se enfoca en una tarea específica")
print()

# 2. Ventajas de la programación modular
print("2. VENTAJAS DE LA PROGRAMACIÓN MODULAR")

print("- Reutilización: Los módulos pueden usarse en diferentes programas")
print("- Mantenimiento: Es más fácil encontrar y corregir errores")
print("- Organización: El código está mejor estructurado")
print("- Colaboración: Diferentes personas pueden trabajar en módulos distintos")
print("- Escalabilidad: Es más fácil añadir nuevas funcionalidades")
print()

# 3. Ejemplo básico sin modularizar
print("3. CÓDIGO SIN MODULARIZAR")

# Todo el código está en un solo lugar, sin organización
cadena = "Hola, mundo!"
longitud = len(cadena)
print("Longitud de la cadena:", longitud)

# Más código mezclado
numero = 42
cuadrado = numero ** 2
print("Cuadrado del número:", cuadrado)

# Aún más código sin organizar
lista_numeros = [1, 2, 3, 4, 5]
suma_total = sum(lista_numeros)
print("Suma de la lista:", suma_total)
print()

# 4. Ejemplo modularizado con funciones
print("4. CÓDIGO MODULARIZADO CON FUNCIONES")

def calcular_longitud_cadena(texto):
    """Módulo para calcular la longitud de una cadena"""
    return len(texto)

def calcular_cuadrado(numero):
    """Módulo para calcular el cuadrado de un número"""
    return numero ** 2

def calcular_suma_lista(lista):
    """Módulo para calcular la suma de una lista"""
    return sum(lista)

# Ahora usamos los módulos (funciones)
cadena = "Hola, mundo!"
longitud = calcular_longitud_cadena(cadena)
print("Longitud de la cadena (modular):", longitud)

numero = 42
cuadrado = calcular_cuadrado(numero)
print("Cuadrado del número (modular):", cuadrado)

lista_numeros = [1, 2, 3, 4, 5]
suma_total = calcular_suma_lista(lista_numeros)
print("Suma de la lista (modular):", suma_total)
print()

# 5. Módulos más complejos
print("5. MÓDULOS MÁS COMPLEJOS")

def procesar_texto(texto):
    """Módulo completo para procesar texto"""
    resultado = {
        'original': texto,
        'longitud': len(texto),
        'mayusculas': texto.upper(),
        'minusculas': texto.lower(),
        'palabras': len(texto.split()),
        'sin_espacios': texto.replace(' ', '')
    }
    return resultado

def calcular_estadisticas(numeros):
    """Módulo para calcular estadísticas de una lista"""
    if not numeros:
        return None
    
    estadisticas = {
        'cantidad': len(numeros),
        'suma': sum(numeros),
        'promedio': sum(numeros) / len(numeros),
        'maximo': max(numeros),
        'minimo': min(numeros)
    }
    return estadisticas

# Usando los módulos complejos
texto_ejemplo = "Python es un lenguaje poderoso"
info_texto = procesar_texto(texto_ejemplo)
print("Información del texto:")
for clave, valor in info_texto.items():
    print(f"  {clave}: {valor}")

numeros_ejemplo = [10, 25, 30, 15, 40, 5]
stats = calcular_estadisticas(numeros_ejemplo)
print("\nEstadísticas de los números:")
for clave, valor in stats.items():
    print(f"  {clave}: {valor}")
print()

# 6. Módulos con clases
print("6. MÓDULOS CON CLASES")

class CalculadoraBasica:
    """Módulo de clase para operaciones matemáticas básicas"""
    
    def sumar(self, a, b):
        return a + b
    
    def restar(self, a, b):
        return a - b
    
    def multiplicar(self, a, b):
        return a * b
    
    def dividir(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Error: División por cero"

class GestorArchivos:
    """Módulo de clase para gestión de archivos"""
    
    def crear_archivo_temporal(self, contenido):
        """Simula la creación de un archivo temporal"""
        return f"Archivo creado con: {contenido[:20]}..."
    
    def validar_extension(self, nombre_archivo, extensiones_validas):
        """Valida si un archivo tiene una extensión permitida"""
        extension = nombre_archivo.split('.')[-1].lower()
        return extension in extensiones_validas

# Usando los módulos de clases
calc = CalculadoraBasica()
print("Operaciones con CalculadoraBasica:")
print("5 + 3 =", calc.sumar(5, 3))
print("10 - 4 =", calc.restar(10, 4))
print("6 * 7 =", calc.multiplicar(6, 7))
print("15 / 3 =", calc.dividir(15, 3))

gestor = GestorArchivos()
print("\nGestión de archivos:")
print(gestor.crear_archivo_temporal("Este es el contenido del archivo"))
print("¿Es válido 'documento.pdf'?", gestor.validar_extension("documento.pdf", ["pdf", "doc", "txt"]))
print("¿Es válido 'imagen.jpg'?", gestor.validar_extension("imagen.jpg", ["pdf", "doc", "txt"]))
print()

# 7. Principios de la programación modular
print("7. PRINCIPIOS DE LA PROGRAMACIÓN MODULAR")

print("- Cohesión: Cada módulo debe tener una responsabilidad clara")
print("- Acoplamiento bajo: Los módulos deben ser independientes entre sí")
print("- Reutilización: Los módulos deben poder usarse en diferentes contextos")
print("- Encapsulación: Los detalles internos deben estar ocultos")
print("- Interfaz clara: Los módulos deben tener una forma clara de usarse")
print()

# 8. Ejemplo de módulo mal diseñado vs bien diseñado
print("8. COMPARACIÓN: MÓDULO MAL VS BIEN DISEÑADO")

# Módulo mal diseñado (hace demasiadas cosas)
def modulo_malo(datos):
    """Módulo que hace demasiadas cosas diferentes"""
    # Procesa texto
    if isinstance(datos, str):
        resultado = datos.upper()
    # Procesa números
    elif isinstance(datos, (int, float)):
        resultado = datos ** 2
    # Procesa listas
    elif isinstance(datos, list):
        resultado = sum(datos)
    else:
        resultado = "Tipo no soportado"
    
    # También imprime (responsabilidad extra)
    print(f"Resultado procesado: {resultado}")
    return resultado

# Módulos bien diseñados (cada uno con una responsabilidad)
def procesar_texto_modular(texto):
    """Módulo específico para procesar texto"""
    return texto.upper()

def procesar_numero_modular(numero):
    """Módulo específico para procesar números"""
    return numero ** 2

def procesar_lista_modular(lista):
    """Módulo específico para procesar listas"""
    return sum(lista)

def mostrar_resultado(resultado, descripcion="Resultado"):
    """Módulo específico para mostrar resultados"""
    print(f"{descripcion}: {resultado}")

# Comparación de uso
print("Usando módulo mal diseñado:")
modulo_malo("hola mundo")
modulo_malo(5)

print("\nUsando módulos bien diseñados:")
texto_resultado = procesar_texto_modular("hola mundo")
mostrar_resultado(texto_resultado, "Texto procesado")

numero_resultado = procesar_numero_modular(5)
mostrar_resultado(numero_resultado, "Número procesado")
print()

# 9. Beneficios en proyectos grandes
print("9. BENEFICIOS EN PROYECTOS GRANDES")

print("En proyectos grandes, la programación modular permite:")
print("- Dividir el trabajo entre múltiples desarrolladores")
print("- Probar cada módulo por separado")
print("- Actualizar partes específicas sin afectar el resto")
print("- Reutilizar código en diferentes partes del proyecto")
print("- Mantener el código organizado y fácil de entender")
