""" Practica 30: Introducción a las clases en Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. ¿Qué es una clase?
print("1. CONCEPTO DE CLASE")

# Una clase es como un molde o plantilla que define las características y comportamientos
# que tendrán los objetos creados a partir de ella
print("Una clase es un molde para crear objetos con características similares")
print("Define qué atributos y métodos tendrán los objetos")
print()

# 2. Sintaxis básica de una clase
print("2. SINTAXIS BÁSICA")

# La sintaxis más simple para definir una clase
class NombreClase():
    pass  # pass indica que la clase está vacía

print("Clase básica definida con 'class NombreClase():'")
print()

# 3. Clase con bloque de código
print("3. CLASE CON CONTENIDO")

class NombreClase():
    # Bloque de código de la clase
    # Aquí van los atributos y métodos
    pass

print("Las clases pueden contener atributos y métodos en su bloque de código")
print()

# 4. Documentación de clases
print("4. DOCUMENTACIÓN DE CLASES")

class NombreClase():
    """Esta clase servirá para demostrar la documentación"""
    pass

# Podemos acceder a la documentación de la clase
print("Documentación de la clase:", NombreClase.__doc__)
print()

# 5. Clase con atributos y métodos
print("5. CLASE CON ATRIBUTOS Y MÉTODOS")

# Declaración de clase completa con atributos y métodos
class NombreClase():
    # Atributos de clase - variables que pertenecen a la clase
    atributo_1 = "valor 1"
    atributo_2 = "valor 2"

    # Métodos - funciones que pertenecen a la clase
    def metodo_1(self):
        print("Método de clase ejecutándose")
        
    def metodo_2(self):
        print("Segundo método de clase")

print("Clase definida con atributos y métodos")
print("Atributos:", NombreClase.atributo_1, NombreClase.atributo_2)
print()

# 6. Ejemplo práctico: Clase Vehículo
print("6. EJEMPLO PRÁCTICO: CLASE VEHÍCULO")

# Se declara la clase vehiculo con atributos realistas
class Vehiculo():
    # Atributos de clase con valores por defecto
    color = None           # Color del vehículo
    longitud_metros = None # Longitud en metros
    ruedas = 4            # Número de ruedas (por defecto 4)

    # Métodos que representan acciones del vehículo
    def arrancar(self):
        print("El motor ha arrancado.")

    def detener(self):
        print("El motor está detenido.")

print("Clase Vehiculo creada con atributos: color, longitud_metros, ruedas")
print("Y métodos: arrancar(), detener()")
print()

# 7. Creando objetos de la clase Vehículo
print("7. CREANDO OBJETOS")

# Instanciamos objetos de la clase Vehículo
vehiculo1 = Vehiculo()
vehiculo2 = Vehiculo()

print("Vehículo 1 creado:", vehiculo1)
print("Vehículo 2 creado:", vehiculo2)
print()

# 8. Accediendo a atributos de los objetos
print("8. ACCEDIENDO A ATRIBUTOS")

print("Ruedas del vehículo 1:", vehiculo1.ruedas)
print("Color del vehículo 1:", vehiculo1.color)

# Modificamos atributos de cada vehículo por separado
vehiculo1.color = "rojo"
vehiculo1.longitud_metros = 4.5

vehiculo2.color = "azul"
vehiculo2.longitud_metros = 3.8

print("Después de modificar:")
print("Vehículo 1 - Color:", vehiculo1.color, "Longitud:", vehiculo1.longitud_metros)
print("Vehículo 2 - Color:", vehiculo2.color, "Longitud:", vehiculo2.longitud_metros)
print()

# 9. Llamando métodos de los objetos
print("9. LLAMANDO MÉTODOS")

print("Vehículo 1:")
vehiculo1.arrancar()
vehiculo1.detener()

print("Vehículo 2:")
vehiculo2.arrancar()
vehiculo2.detener()
print()

# 10. Todo en Python es un objeto
print("10. TODO EN PYTHON ES UN OBJETO")

# Incluso los tipos básicos como string son objetos con métodos
texto = "Python: El poder de los objetos."
print("Tipo de 'texto':", type(texto))

# Los strings tienen métodos como upper()
mayusculas = texto.upper()
print("Texto original:", texto)
print("En mayúsculas:", mayusculas)
print()

# 11. Verificando tipos de objetos
print("11. VERIFICANDO TIPOS")

print("¿vehiculo1 es instancia de Vehiculo?", isinstance(vehiculo1, Vehiculo))
print("¿texto es instancia de str?", isinstance(texto, str))
print("¿vehiculo1 es instancia de str?", isinstance(vehiculo1, str))
print()

# 12. Múltiples clases en un programa
print("12. MÚLTIPLES CLASES")

class Persona():
    """Clase que representa a una persona"""
    nombre = None
    edad = None
    
    def saludar(self):
        print(f"Hola, soy {self.nombre}")

class Animal():
    """Clase que representa un animal"""
    especie = None
    sonido = None
    
    def hacer_sonido(self):
        print(f"El {self.especie} hace {self.sonido}")

# Creamos objetos de diferentes clases
persona = Persona()
persona.nombre = "Ana"
persona.edad = 25

animal = Animal()
animal.especie = "perro"
animal.sonido = "guau"

print("Objetos de diferentes clases:")
persona.saludar()
animal.hacer_sonido()
print()

# 13. Convenciones y buenas prácticas
print("13. BUENAS PRÁCTICAS")

print("- Usa PascalCase para nombres de clases (ej: MiClase)")
print("- Usa nombres descriptivos y en singular")
print("- Incluye documentación con docstrings")
print("- Organiza atributos y métodos de forma lógica")
print("- Los métodos siempre deben recibir 'self' como primer parámetro")
