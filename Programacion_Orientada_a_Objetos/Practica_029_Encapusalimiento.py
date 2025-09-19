""" Practica 29: ¿Qué es el Encapsulamiento? - Atributos privados """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Clase con atributos públicos
print("1. CLASE CON ATRIBUTOS PÚBLICOS")

class UsuariosPublicos:
    def __init__(self, nid, alias, nombre, apellidos, password):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos
        self.password = password  # Atributo público

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")
        print("La contraseña es: " + self.password)

usuario_publico = UsuariosPublicos("001", "TestUser", "Juan", "Pérez", "123456")
print("Contraseña accesible:", usuario_publico.password)  # Se puede acceder directamente
print()

# 2. Problema de los atributos públicos
print("2. PROBLEMA DE LOS ATRIBUTOS PÚBLICOS")

# Cualquiera puede modificar la contraseña directamente
usuario_publico.password = "hackeado"
print("Contraseña modificada externamente:", usuario_publico.password)
print("Esto es un problema de seguridad")
print()

# 3. Clase con atributos privados
print("3. CLASE CON ATRIBUTOS PRIVADOS")

class Usuarios:
    def __init__(self, nid, alias, nombre, apellidos, password):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos
        self.__password = password  # Atributo privado con __

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")
        print("La contraseña es: " + self.__password)

usuario1 = Usuarios("002", "PdePython", "Paula", "Vega García", "h$6pOcN9YDub")
print("Usuario creado con atributo privado")
print()

# 4. Mostrar datos desde dentro de la clase
print("4. ACCESO DESDE DENTRO DE LA CLASE")

usuario1.muestra_datos()  # Funciona porque está dentro de la clase
print()

# 5. Intentar acceder al atributo privado desde fuera
print("5. INTENTO DE ACCESO DESDE FUERA")

# Intentar acceder directamente al atributo privado
try:
    print("Contraseña:", usuario1.__password)
except AttributeError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 6. Intentar modificar el atributo privado
print("6. INTENTO DE MODIFICACIÓN DESDE FUERA")

try:
    usuario1.__password = "nueva_password"
    print("Contraseña modificada")
except AttributeError as e:
    print("Error capturado:", type(e).__name__, "-", e)

# Verificar que la contraseña original no cambió
usuario1.muestra_datos()
print()

# 7. Comparar atributos públicos vs privados
print("7. COMPARACIÓN: PÚBLICO VS PRIVADO")

print("Atributos públicos accesibles:")
print("Nombre:", usuario1.nombre)
print("Alias:", usuario1.alias)

print("\nAtributo privado NO accesible:")
print("La contraseña está protegida y no se puede acceder directamente")
print()

# 8. Ventajas del encapsulamiento
print("8. VENTAJAS DEL ENCAPSULAMIENTO")

print("- Protege datos sensibles como contraseñas")
print("- Evita modificaciones accidentales")
print("- Controla el acceso a la información")
print("- Mejora la seguridad del código")
print("- Permite validaciones antes de cambiar datos")
print()

# 9. Métodos para acceso controlado
print("9. MÉTODOS PARA ACCESO CONTROLADO")

class UsuariosSeguro:
    def __init__(self, nid, alias, nombre, apellidos, password):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos
        self.__password = password

    def cambiar_password(self, password_actual, password_nueva):
        if self.__password == password_actual:
            self.__password = password_nueva
            print("Contraseña cambiada exitosamente")
        else:
            print("Contraseña actual incorrecta")

    def verificar_password(self, password):
        return self.__password == password

usuario_seguro = UsuariosSeguro("003", "SecureUser", "Ana", "García", "mi_password")

# Cambiar contraseña de forma segura
usuario_seguro.cambiar_password("mi_password", "nueva_password_segura")

# Verificar contraseña
print("¿Contraseña correcta?", usuario_seguro.verificar_password("nueva_password_segura"))
