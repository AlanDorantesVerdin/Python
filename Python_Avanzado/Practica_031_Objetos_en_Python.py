
"""
Tema: Objetos en Python: Aprende los conceptos esenciales de OOP
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora los fundamentos de la Programación Orientada a Objetos (OOP) en Python, cubriendo la definición de clases, creación de objetos, atributos, métodos y el manejo de errores comunes.
"""

# =============================================================================
# SECCIÓN 1: INTRODUCCIÓN A LAS CLASES Y OBJETOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 1: INTRODUCCIÓN A LAS CLASES Y OBJETOS".center(80))
print("="*80 + "\n")

# Explicación: Una clase es un plano o plantilla para crear objetos.
# Define un conjunto de atributos (características) y métodos (comportamientos)
# que los objetos creados a partir de ella tendrán.

# 1.1 Declaración de una clase básica
print("1.1 Declaración de una clase básica\n")

class NombreClase:
    """Clase de ejemplo sin atributos ni métodos definidos inicialmente."""
    pass # 'pass' es una operación nula; no hace nada.

# Explicación: Un objeto es una instancia de una clase. Es una entidad real
# que se crea a partir del plano de la clase.

# 1.2 Creación de un objeto (instancia de la clase)
print("1.2 Creación de un objeto (instancia de la clase)\n")

objeto = NombreClase()
print(f"Hemos creado un objeto: {objeto}")
print("Este objeto es una instancia de la clase 'NombreClase'.")
print("\n" + "-"*80 + "\n")

# =============================================================================
# SECCIÓN 2: ATRIBUTOS DE CLASE Y DE INSTANCIA
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 2: ATRIBUTOS DE CLASE Y DE INSTANCIA".center(80))
print("="*80 + "\n")

# Explicación: Los atributos son variables asociadas a una clase o a un objeto.
# Pueden almacenar datos que describen el estado del objeto.

# 2.1 Clase con atributos de clase y un método
print("2.1 Clase con atributos de clase y un método\n")

class Vehiculo:
    """Clase Vehiculo para demostrar atributos y métodos básicos."""
    # Atributos de clase: Compartidos por todas las instancias de la clase.
    # Se definen directamente dentro de la clase, fuera de cualquier método.
    ruedas = 4
    motor_encendido = False

    # Atributos de instancia: Se inicializan en el método __init__.
    # Cada objeto tendrá su propia copia de estos atributos.
    def __init__(self, color, longitud_metros):
        self.color = color
        self.longitud_metros = longitud_metros
        self.velocidad_maxima = 0 # Valor por defecto

    # Método: Una función asociada a la clase que opera sobre los objetos.
    def arrancar(self):
        """Enciende el motor del vehículo."""
        if not self.motor_encendido:
            self.motor_encendido = True
            print(f"El {self.color} vehículo ha arrancado. ¡Listo para rodar!")
        else:
            print("El motor ya está encendido.")

    def detener(self):
        """Apaga el motor del vehículo."""
        if self.motor_encendido:
            self.motor_encendido = False
            print(f"El {self.color} vehículo se ha detenido.")
        else:
            print("El motor ya está detenido.")

    def describir(self):
        """Muestra una descripción detallada del vehículo."""
        print(f"\n--- Descripción del Vehículo ---")
        print(f"Color: {self.color}")
        print(f"Longitud: {self.longitud_metros} metros")
        print(f"Ruedas: {self.ruedas}")
        print(f"Velocidad Máxima: {self.velocidad_maxima} km/h")
        print(f"Motor Encendido: {self.motor_encendido}")
        print(f"--------------------------------")

# 2.2 Creación de múltiples objetos y acceso a atributos
print("2.2 Creación de múltiples objetos y acceso a atributos\n")

# Instanciamos dos objetos de tipo Vehiculo con diferentes características.
# Cada objeto es independiente y tiene sus propios atributos de instancia.
objeto_vehiculo_1 = Vehiculo("Negro", 4.5)
objeto_vehiculo_2 = Vehiculo("Azul", 3.8)

print(f"Objeto 1: {objeto_vehiculo_1}")
print(f"Objeto 2: {objeto_vehiculo_2}")

print("\nAccediendo a atributos de clase (compartidos):")
print(f"Ruedas del Vehículo 1: {objeto_vehiculo_1.ruedas}") # Acceso a atributo de clase
print(f"Ruedas del Vehículo 2: {objeto_vehiculo_2.ruedas}")
print(f"Ruedas de la Clase Vehiculo: {Vehiculo.ruedas}") # Acceso directo a través de la clase

print("\nAccediendo a atributos de instancia (propios de cada objeto):")
print(f"Color del Vehículo 1: {objeto_vehiculo_1.color}")
print(f"Color del Vehículo 2: {objeto_vehiculo_2.color}")

print("\n" + "-"*80 + "\n")

# =============================================================================
# SECCIÓN 3: MODIFICACIÓN DE ATRIBUTOS Y ATRIBUTOS DINÁMICOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 3: MODIFICACIÓN DE ATRIBUTOS Y ATRIBUTOS DINÁMICOS".center(80))
print("="*80 + "\n")

# 3.1 Reasignación de valores a atributos de instancia
print("3.1 Reasignación de valores a atributos de instancia\n")

print("Colores iniciales:")
print(f"Vehículo 1: {objeto_vehiculo_1.color}")
print(f"Vehículo 2: {objeto_vehiculo_2.color}")

# Reasignamos un nuevo valor para el atributo 'color' de cada objeto.
# Esto solo afecta a la instancia específica.
objeto_vehiculo_1.color = "Rojo"
objeto_vehiculo_2.color = "Verde"

print("\nColores después de la reasignación:")
print(f"Vehículo 1: {objeto_vehiculo_1.color}")
print(f"Vehículo 2: {objeto_vehiculo_2.color}")

# 3.2 Añadiendo atributos dinámicamente a un objeto
print("\n3.2 Añadiendo atributos dinámicamente a un objeto\n")

# Explicación: Python permite añadir nuevos atributos a un objeto
# después de su creación. Esto es útil para atributos muy específicos
# que no todas las instancias de la clase necesitan.

objeto_vehiculo_1.velocidad_maxima = 161 # Añadimos un atributo solo a objeto_vehiculo_1
print(f"Velocidad máxima del Vehículo 1: {objeto_vehiculo_1.velocidad_maxima} km/h")

# 3.3 Manejo de errores: Acceso a atributos inexistentes
print("\n3.3 Manejo de errores: Acceso a atributos inexistentes\n")

# Explicación: Intentar acceder a un atributo que no existe en un objeto
# o en su clase resultará en un AttributeError. Es importante manejar
# estos casos para evitar que el programa falle inesperadamente.

try:
    print(f"Intentando acceder a velocidad_maxima del Vehículo 2: {objeto_vehiculo_2.velocidad_maxima} km/h")
except AttributeError as e:
    print(f"¡Error! Se produjo un AttributeError: {e}")
    print("Esto ocurre porque 'velocidad_maxima' no fue definido para objeto_vehiculo_2.")
    print("En la definición de la clase, 'velocidad_maxima' se inicializa en __init__,")
    print("pero solo se modificó para objeto_vehiculo_1 en el ejemplo anterior.")

# Para que ambos vehículos tengan velocidad_maxima, deberíamos haberla asignado
# a ambos o haberla inicializado en el constructor __init__ con un valor por defecto.
# (Ya lo hicimos en la definición de la clase Vehiculo más arriba, pero este ejemplo
# ilustra el error si se añade dinámicamente a uno solo).

print("\n" + "-"*80 + "\n")

# =============================================================================
# SECCIÓN 4: MÉTODOS DE INSTANCIA
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 4: MÉTODOS DE INSTANCIA".center(80))
print("="*80 + "\n")

# Explicación: Los métodos son funciones que pertenecen a una clase.
# Permiten a los objetos realizar acciones o cambiar su estado.
# El primer parámetro de un método de instancia siempre es 'self',
# que hace referencia a la instancia del objeto que llama al método.

# 4.1 Invocación de métodos en objetos
print("4.1 Invocación de métodos en objetos\n")

objeto_vehiculo_1.describir()
objeto_vehiculo_2.describir()

print("\nAhora, vamos a arrancar el Vehículo 1 y detener el Vehículo 2.")
objeto_vehiculo_1.arrancar() # Llama al método arrancar del objeto_vehiculo_1
objeto_vehiculo_2.detener()  # Llama al método detener del objeto_vehiculo_2

print("\nIntentando arrancar un motor ya encendido (Vehículo 1):")
objeto_vehiculo_1.arrancar()

print("\nIntentando detener un motor ya detenido (Vehículo 2):")
objeto_vehiculo_2.detener()

print("\nEstado actual de los vehículos:")
objeto_vehiculo_1.describir()
objeto_vehiculo_2.describir()

print("\n" + "-"*80 + "\n")

# =============================================================================
# SECCIÓN 5: FUNCIONALIDADES EXTRA - HERENCIA (Concepto Avanzado)
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 5: FUNCIONALIDADES EXTRA - HERENCIA (Concepto Avanzado)".center(80))
print("="*80 + "\n")

# Explicación: La herencia es un pilar fundamental de la OOP.
# Permite que una nueva clase (clase hija o subclase) herede atributos
# y métodos de una clase existente (clase padre o superclase).
# Esto promueve la reutilización de código y establece una relación "es un".

# 5.1 Definición de una subclase que hereda de Vehiculo
print("5.1 Definición de una subclase que hereda de Vehiculo\n")

class Coche(Vehiculo):
    """Clase Coche que hereda de Vehiculo y añade atributos específicos."""
    def __init__(self, color, longitud_metros, marca, modelo):
        # Llama al constructor de la clase padre (Vehiculo)
        super().__init__(color, longitud_metros)
        self.marca = marca
        self.modelo = modelo
        self.puertas = 4 # Atributo específico de Coche

    def abrir_puertas(self):
        """Método específico para la clase Coche."""
        print(f"Las {self.puertas} puertas del {self.marca} {self.modelo} se han abierto.")

    def describir(self):
        """Sobreescribe el método describir para incluir detalles del coche."""
        super().describir() # Llama al método describir de la clase padre
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Puertas: {self.puertas}")
        print(f"--------------------------------")

# 5.2 Creación de un objeto de la subclase y uso de métodos heredados y propios
print("\n5.2 Creación de un objeto de la subclase y uso de métodos heredados y propios\n")

mi_coche = Coche("Blanco", 4.2, "Toyota", "Corolla")

print(f"Mi coche es un: {mi_coche.marca} {mi_coche.modelo}")
print(f"Tiene {mi_coche.ruedas} ruedas (heredado de Vehiculo).")

mi_coche.arrancar() # Método heredado
mi_coche.abrir_puertas() # Método propio de Coche
mi_coche.describir() # Método sobreescrito

print("\n" + "="*80)
print("FIN DEL SCRIPT".center(80))
print("="*80 + "\n")

