'''
Tema: Abstracción para Clases de Python
Autor: Alan
Fecha: 2025-09-18
'''

# 1. INTRODUCCIÓN A LA ABSTRACCIÓN

# La abstracción es un pilar de la Programación Orientada a Objetos (POO) que nos permite
# definir una estructura base para un conjunto de clases. Piénsalo como un "contrato"
# que obliga a las clases hijas a implementar ciertos métodos, garantizando una interfaz común.
# En Python, esto se logra con el módulo `abc` (Abstract Base Classes).

from abc import ABC, abstractmethod

print("--- 1. CONCEPTOS BÁSICOS DE ABSTRACCIÓN ---")

# 2. CREACIÓN DE UNA CLASE ABSTRACTA

# Para crear una clase abstracta, esta debe heredar de `ABC`.
# Los métodos que queremos que las clases hijas implementen se marcan con `@abstractmethod`.

class Animal(ABC):
    '''
    Esta es una clase abstracta que define la estructura básica para cualquier animal.
    No se puede instanciar directamente, solo a través de sus clases derivadas.
    '''
    @abstractmethod
    def hablar(self):
        '''Este método debe ser implementado por cualquier clase que herede de Animal.'''
        pass

    @abstractmethod
    def moverse(self):
        '''Otro método abstracto para definir el movimiento del animal.'''
        pass

print("Clase abstracta 'Animal' definida con éxito.")
print()

# 3. IMPLEMENTACIÓN DE CLASES CONCRETAS

# Una clase "concreta" es aquella que hereda de una clase abstracta e implementa
# TODOS sus métodos abstractos. Si no implementa alguno, también se considerará abstracta.

class Perro(Animal):
    '''Clase concreta que representa a un perro.'''
    def hablar(self):
        print("Perro dice: ¡Woof!")

    def moverse(self):
        print("El perro corre alegremente.")

class Gato(Animal):
    '''Clase concreta que representa a un gato.'''
    def hablar(self):
        print("Gato maúlla: ¡Meow!")

    def moverse(self):
        print("El gato camina con sigilo.")

print("--- 3. USO DE LAS CLASES CONCRETAS ---")

# Creamos instancias de nuestras clases concretas y llamamos a sus métodos.
mi_perro = Perro()
mi_gato = Gato()

print("Interactuando con el perro:")
mi_perro.hablar()
mi_perro.moverse()

print()

print("Interactuando con el gato:")
mi_gato.hablar()
mi_gato.moverse()

print()

# 4. MANEJO DE ERRORES: ¿QUÉ PASA SI NO IMPLEMENTAMOS LOS MÉTODOS?

# El siguiente código está comentado porque generaría un error.
# Python nos impide crear una instancia de una clase que no ha cumplido el "contrato"
# de la clase abstracta, lo cual es una gran ventaja para evitar errores.

print("--- 4. ERRORES COMUNES Y SU PREVENCIÓN ---")

class Pez(Animal):
    '''Esta clase dará error porque no implementa el método `hablar`.'''
    def moverse(self):
        print("El pez nada en el agua.")

try:
    mi_pez = Pez()
    print("Intentando crear una instancia de Pez...")
except TypeError as e:
    print("ERROR EDUCATIVO: No se puede crear una instancia de la clase 'Pez'.")
    print(f"Motivo: {e}")
    print("Esto ocurre porque la clase 'Pez' no implementó el método abstracto 'hablar' de la clase 'Animal'.")

print()

# Tampoco podemos instanciar la clase abstracta directamente.
try:
    animal_generico = Animal()
    print("Intentando crear una instancia de Animal...")
except TypeError as e:
    print("ERROR EDUCATIVO: No se puede crear una instancia de la clase abstracta 'Animal'.")
    print(f"Motivo: {e}")
    print("Las clases abstractas solo sirven como plantillas, no como objetos utilizables.")

print()

# 5. FUNCIONALIDAD EXTRA: POLIMORFISMO CON CLASES ABSTRACTAS

# La abstracción facilita el polimorfismo. Podemos tratar a todos los objetos
# (Perro, Gato) como si fueran del tipo `Animal` y llamar a sus métodos de forma genérica.

print("--- 5. DEMOSTRACIÓN DE POLIMORFISMO ---")

animales = [Perro(), Gato()] # Una lista de diferentes animales

print("Recorriendo la lista de animales y llamando a sus métodos:")
for animal in animales:
    print(f"\nInteractuando con un objeto de tipo: {type(animal).__name__}")
    animal.hablar()
    animal.moverse()

print("\n--- FIN DE LA DEMOSTRACIÓN ---")
print("La abstracción nos ayuda a escribir código más seguro, organizado y escalable.")

