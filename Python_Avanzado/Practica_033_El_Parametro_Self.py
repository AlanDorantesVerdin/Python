
"""
Tema: El parámetro 'self' de Python para principiantes
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora el concepto fundamental del parámetro 'self' en Python, esencial para la Programación Orientada a Objetos (POO). A través de ejemplos prácticos, se demuestra cómo 'self' permite a los objetos referenciarse a sí mismos y acceder a sus atributos y métodos.
"""

# =============================================================================
# 1. INTRODUCCIÓN AL PARÁMETRO 'SELF'
# =============================================================================
print("\n--- SECCIÓN 1: INTRODUCCIÓN AL PARÁMETRO 'SELF' ---")
print("El parámetro 'self' es una convención en Python para referirse a la instancia de la clase actual.")
print("Es el primer parámetro de cualquier método de instancia y debe estar presente.")
print("Aunque se llama 'self' por convención, podrías usar otro nombre, pero no es recomendable.")

# =============================================================================
# 2. DEFINICIÓN BÁSICA DE UNA CLASE SIN 'SELF' (EJEMPLO INCORRECTO INICIAL)
# =============================================================================
print("\n--- SECCIÓN 2: DEFINICIÓN BÁSICA DE UNA CLASE SIN 'SELF' (EJEMPLO INCORRECTO INICIAL) ---")
print("Primero, veamos un ejemplo de cómo NO se debe definir un método sin 'self' para entender su necesidad.")

class Coche_Incorrecto:
    # Este método no tiene 'self' y no puede acceder a atributos de instancia.
    def __init__(color, longitud_metros, ruedas):
        # Intento de asignar atributos directamente, lo cual fallará.
        # Esto es incorrecto porque 'color' aquí es el objeto mismo, no un parámetro.
        print("\n[ERROR EDUCATIVO] Intentando inicializar Coche_Incorrecto sin 'self'.")
        print("Verás un TypeError si intentas crear una instancia de esta clase.")
        # color.color = color # Esto causaría un error en tiempo de ejecución si se descomenta
        # longitud_metros.longitud_metros = longitud_metros
        # ruedas.ruedas = ruedas

# [MANEJO DE ERRORES EDUCATIVO]
try:
    print("Intentando crear una instancia de Coche_Incorrecto...")
    # coche_mal = Coche_Incorrecto("Rojo", 4, 4) # Descomentar para ver el TypeError
    print("No se puede instanciar Coche_Incorrecto directamente debido a la falta de 'self' en __init__.")
    print("El primer argumento de __init__ (y de cualquier método de instancia) debe ser la instancia misma.")
except TypeError as e:
    print(f"[ÉXITO EDUCATIVO] Se produjo el error esperado: {e}")
    print("Esto demuestra la necesidad del parámetro 'self' para referirse a la instancia.")

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 3. DEFINICIÓN DE UNA CLASE CON 'SELF' EN EL CONSTRUCTOR (__INIT__)
# =============================================================================
print("\n--- SECCIÓN 3: DEFINICIÓN DE UNA CLASE CON 'SELF' EN EL CONSTRUCTOR (__INIT__) ---")
print("Ahora, definamos una clase 'Usuario' correctamente, usando 'self' en el método constructor `__init__`.")
print("El método `__init__` es el constructor de la clase y se llama automáticamente al crear un nuevo objeto.")

class Usuario:
    # [COMENTARIO EDUCATIVO] __init__ es el constructor. 'self' se refiere a la instancia que se está creando.
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        # [COMENTARIO EDUCATIVO] Usamos 'self.atributo = valor' para asignar los argumentos
        # a los atributos de la instancia. Cada instancia tendrá sus propios valores.
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono
        print(f"[INFO] Usuario '{self.nombre} {self.apellidos}' creado exitosamente.")

    # [COMENTARIO EDUCATIVO] Los métodos también reciben 'self' como primer parámetro.
    # Esto les permite acceder a los atributos de la instancia (ej. self.nombre).
    def iniciar_sesion(self):
        print(f"[ACCIÓN] El usuario {self.nombre} ha iniciado sesión.")

    def cerrar_sesion(self):
        print(f"[ACCIÓN] El usuario {self.nombre} ha cerrado sesión.")

    def cambiar_nombre_perfil(self, nuevo_nombre):
        nombre_anterior = self.nombre
        self.nombre = nuevo_nombre
        print(f"[ACCIÓN] El nombre de perfil de {nombre_anterior} ha cambiado a {self.nombre}.")

    def mostrar_info(self):
        print("\n--- Información del Usuario ---")
        print(f"Nombre: {self.nombre}")
        print(f"Apellidos: {self.apellidos}")
        print(f"Edad: {self.edad}")
        print(f"Dirección: {self.direccion}")
        print(f"Teléfono: {self.telefono}")
        print("-------------------------------")

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 4. CREACIÓN DE INSTANCIAS (OBJETOS) Y USO DE MÉTODOS
# =============================================================================
print("\n--- SECCIÓN 4: CREACIÓN DE INSTANCIAS (OBJETOS) Y USO DE MÉTODOS ---")
print("Creamos dos instancias de la clase 'Usuario'. Cada una es un objeto independiente.")

# [COMENTARIO EDUCATIVO] Al crear una instancia, no pasamos 'self' explícitamente.
# Python lo hace automáticamente, pasando el objeto recién creado como 'self'.
usuario_1 = Usuario("Enrique", "Barros Fernández",
                     32, "C/Programación Fácil n.º 34",
                     "123456789")
usuario_2 = Usuario("Adriana", "Barca López",
                     28, "Sin dirección",
                     "987654321")

print("\n[INFO] Instancias creadas. Ahora interactuaremos con ellas.")

# [COMENTARIO EDUCATIVO] Llamando a métodos de instancia. Python pasa 'usuario_1' como 'self'.
usuario_1.iniciar_sesion()
usuario_2.iniciar_sesion()

# [COMENTARIO EDUCATIVO] Accediendo a atributos directamente.
print(f"[INFO] El teléfono de {usuario_1.nombre} es {usuario_1.telefono}.")

usuario_1.mostrar_info()
usuario_2.mostrar_info()

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 5. EL PARÁMETRO 'SELF' EN ACCIÓN: MODIFICANDO ATRIBUTOS
# =============================================================================
print("\n--- SECCIÓN 5: EL PARÁMETRO 'SELF' EN ACCIÓN: MODIFICANDO ATRIBUTOS ---")
print("Demostramos cómo un método puede usar 'self' para modificar los atributos de su propia instancia.")

usuario_1.cambiar_nombre_perfil("Enrique_Master")
usuario_1.mostrar_info()

print("[INFO] Observa cómo solo el nombre de usuario_1 ha cambiado, no el de usuario_2.")
usuario_2.mostrar_info()

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 6. ¿QUÉ PASA SI UN MÉTODO NO TIENE 'SELF'? (MÉTODOS ESTÁTICOS Y DE CLASE)
# =============================================================================
print("\n--- SECCIÓN 6: ¿QUÉ PASA SI UN MÉTODO NO TIENE 'SELF'? (MÉTODOS ESTÁTICOS Y DE CLASE) ---")
print("Aunque 'self' es para métodos de instancia, existen métodos que no lo requieren: estáticos y de clase.")
print("Estos métodos no operan sobre una instancia específica, sino sobre la clase o de forma independiente.")

class Configuracion:
    version = "1.0"

    # [COMENTARIO EDUCATIVO] Método de clase: recibe 'cls' (la clase misma) como primer argumento.
    # Puede acceder a atributos de clase (ej. Configuracion.version).
    @classmethod
    def mostrar_version(cls):
        print(f"[INFO] Versión de la aplicación: {cls.version}")

    # [COMENTARIO EDUCATIVO] Método estático: no recibe 'self' ni 'cls'.
    # No puede acceder a atributos de instancia ni de clase directamente.
    # Es como una función normal dentro de la clase.
    @staticmethod
    def mensaje_bienvenida():
        print("[INFO] ¡Bienvenido a nuestra aplicación!")

print("\n[EJEMPLO] Uso de métodos de clase y estáticos:")
Configuracion.mostrar_version()
Configuracion.mensaje_bienvenida()

# [COMENTARIO EDUCATIVO] Intento de llamar a un método de instancia como si fuera de clase (incorrecto).
# Esto generaría un TypeError si el método esperara 'self'.
# try:
#     Usuario.iniciar_sesion() # Esto fallaría porque iniciar_sesion espera 'self'
# except TypeError as e:
#     print(f"[ÉXITO EDUCATIVO] Error al llamar a método de instancia sin objeto: {e}")

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 7. FUNCIONALIDAD EXTRA: HERENCIA Y 'SELF'
# =============================================================================
print("\n--- SECCIÓN 7: FUNCIONALIDAD EXTRA: HERENCIA Y 'SELF' ---")
print("El concepto de 'self' también es crucial en la herencia, donde las clases hijas heredan métodos y atributos.")

class Administrador(Usuario):
    def __init__(self, nombre, apellidos, edad, direccion, telefono, rol):
        # [COMENTARIO EDUCATIVO] super().__init__() llama al constructor de la clase padre (Usuario).
        # 'self' se pasa implícitamente al constructor del padre.
        super().__init__(nombre, apellidos, edad, direccion, telefono)
        self.rol = rol
        print(f"[INFO] Administrador '{self.nombre}' con rol '{self.rol}' creado.")

    def gestionar_usuarios(self):
        print(f"[ACCIÓN] El administrador {self.nombre} está gestionando usuarios.")

# [EJEMPLO] Creación y uso de una instancia de la clase hija.
admin_1 = Administrador("Carlos", "García", 45, "C/Central 1", "555112233", "SuperAdmin")
admin_1.iniciar_sesion() # Método heredado de Usuario
admin_1.gestionar_usuarios() # Método propio de Administrador
admin_1.mostrar_info()
print(f"[INFO] Rol del administrador: {admin_1.rol}")

print("\n--------------------------------------------------------------------------------")

# =============================================================================
# 8. CONCLUSIÓN
# =============================================================================
print("\n--- SECCIÓN 8: CONCLUSIÓN ---")
print("Hemos explorado el parámetro 'self' en Python, entendiendo su rol fundamental en la POO.")
print("Permite a los objetos interactuar con sus propios datos y comportamientos.")
print("Dominar 'self' es clave para escribir código Python orientado a objetos eficaz y comprensible.")
print("¡Sigue practicando para consolidar tu aprendizaje!")

print("\n--- FIN DEL SCRIPT ---")

