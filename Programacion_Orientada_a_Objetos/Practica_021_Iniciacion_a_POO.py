""" Practica 21: Iniciación a la Programación Orientada a Objetos con Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. ¿Qué es la Programación Orientada a Objetos?
print("1. INTRODUCCIÓN A LA POO")

# La Programación Orientada a Objetos (POO) es un paradigma de programación que organiza
# el código en "objetos" que contienen datos (atributos) y funciones (métodos)
print("La POO nos permite modelar el mundo real usando clases y objetos")
print("Una clase es como un molde o plantilla para crear objetos")
print()

# 2. Sintaxis básica de una clase
print("2. SINTAXIS BÁSICA DE UNA CLASE")

# La palabra clave 'class' define una nueva clase
# Por convención, los nombres de clase usan PascalCase (primera letra mayúscula)
class NombreClase:
    pass  # pass indica que la clase está vacía por ahora

print("Clase 'NombreClase' definida correctamente")
print("Tipo de la clase:", type(NombreClase))
print()

# 3. Creación de objetos (instanciación)
print("3. CREACIÓN DE OBJETOS")

# Para crear un objeto, llamamos a la clase como si fuera una función
primer_objeto = NombreClase()
segundo_objeto = NombreClase()

print("Primer objeto creado:", primer_objeto)
print("Segundo objeto creado:", segundo_objeto)
print("Tipo del objeto:", type(primer_objeto))
print()

# 4. Los objetos son únicos
print("4. CADA OBJETO ES ÚNICO")

# Aunque vengan de la misma clase, cada objeto es una instancia independiente
print("¿Son el mismo objeto?", primer_objeto is segundo_objeto)
print("ID del primer objeto:", id(primer_objeto))
print("ID del segundo objeto:", id(segundo_objeto))
print()

# 5. Ejemplo práctico: Clase Persona
print("5. EJEMPLO PRÁCTICO: CLASE PERSONA")

class Persona:
    """Clase que representa a una persona básica"""
    pass

# Creamos varias personas
persona1 = Persona()
persona2 = Persona()
persona3 = Persona()

print("Personas creadas:")
print("Persona 1:", persona1)
print("Persona 2:", persona2) 
print("Persona 3:", persona3)
print()

# 6. Verificando tipos de objetos
print("6. VERIFICANDO TIPOS")

# Podemos verificar si un objeto pertenece a una clase específica
print("¿persona1 es instancia de Persona?", isinstance(persona1, Persona))
print("¿persona1 es instancia de NombreClase?", isinstance(persona1, NombreClase))
print()

# 7. Diferencia entre clase y objeto
print("7. DIFERENCIA ENTRE CLASE Y OBJETO")

print("Clase Persona:", Persona)
print("Objeto persona1:", persona1)
print("La clase es el molde, el objeto es lo que se crea con ese molde")
print()

# 8. Múltiples clases en el mismo programa
print("8. MÚLTIPLES CLASES")

class Animal:
    """Clase que representa un animal"""
    pass

class Vehiculo:
    """Clase que representa un vehículo"""
    pass

# Creamos objetos de diferentes clases
mi_animal = Animal()
mi_vehiculo = Vehiculo()

print("Animal creado:", mi_animal)
print("Vehículo creado:", mi_vehiculo)
print("¿El animal es un vehículo?", isinstance(mi_animal, Vehiculo))
print()

# 9. Convenciones de nomenclatura
print("9. CONVENCIONES DE NOMENCLATURA")

# Buenas prácticas para nombres de clases:
# - PascalCase (primera letra de cada palabra en mayúscula)
# - Nombres descriptivos y en singular
# - Evitar abreviaciones confusas

class CuentaBancaria:  # Correcto: PascalCase, descriptivo
    pass

class UsuarioSistema:  # Correcto: PascalCase, descriptivo
    pass

print("Clases con nombres descriptivos creadas correctamente")
print("Recuerda: las clases usan PascalCase, las variables snake_case")
