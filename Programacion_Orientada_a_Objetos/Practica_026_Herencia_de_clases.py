""" Practica 26: Herencia de clases con Python - Superclases y subclases """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Problema: clases con código duplicado
print("1. PROBLEMA: CÓDIGO DUPLICADO")

# Clase para usuarios normales
class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")

# Clase para usuarios premium (código duplicado)
class UsuariosPremium:
    tipo_usuario = "Premium"
    publicidad = False

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")

print("Clases definidas con código duplicado")
print()

# 2. Usar las clases duplicadas
print("2. USAR LAS CLASES DUPLICADAS")

usuario1 = Usuarios("001", "raulito43", "Raúl", "Fernández Gomila")
usuario1.muestra_datos()
print("Tipo de usuario:", usuario1.tipo_usuario)
print()

usuario2 = UsuariosPremium("002", "premium_user", "Ana", "García López")
usuario2.muestra_datos()
print("Tipo de usuario:", usuario2.tipo_usuario)
print()

# 3. Solución: herencia
print("3. SOLUCIÓN: HERENCIA")

# Redefinir la clase base (superclase)
class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")

# Clase que hereda de Usuarios (subclase)
class UsuariosPremium(Usuarios):
    tipo_usuario = "Premium"
    publicidad = False

print("UsuariosPremium ahora hereda de Usuarios")
print()

# 4. Usar la herencia
print("4. USAR LA HERENCIA")

# La subclase hereda todos los métodos y atributos de la superclase
usuario_premium = UsuariosPremium("003", "vip_user", "Carlos", "Martín Ruiz")
usuario_premium.muestra_datos()  # Método heredado
print("Tipo de usuario:", usuario_premium.tipo_usuario)  # Atributo sobrescrito
print("Publicidad:", usuario_premium.publicidad)  # Atributo sobrescrito
print()

# 5. Comparar superclase y subclase
print("5. COMPARAR SUPERCLASE Y SUBCLASE")

usuario_normal = Usuarios("004", "normal_user", "María", "López Sánchez")
usuario_premium = UsuariosPremium("005", "premium_user", "José", "García Pérez")

print("Usuario normal:")
usuario_normal.muestra_datos()
print("Tipo:", usuario_normal.tipo_usuario, "- Publicidad:", usuario_normal.publicidad)

print("\nUsuario premium:")
usuario_premium.muestra_datos()
print("Tipo:", usuario_premium.tipo_usuario, "- Publicidad:", usuario_premium.publicidad)
print()

# 6. Ventajas de la herencia
print("6. VENTAJAS DE LA HERENCIA")

print("- Reutilización de código: no duplicamos métodos")
print("- Mantenimiento: cambios en la superclase afectan a todas las subclases")
print("- Organización: jerarquía clara de clases")
print("- Extensibilidad: fácil crear nuevos tipos de usuarios")
print()

# 7. Crear más subclases
print("7. CREAR MÁS SUBCLASES")

class UsuariosVIP(Usuarios):
    tipo_usuario = "VIP"
    publicidad = False
    soporte_prioritario = True

class UsuariosAdmin(Usuarios):
    tipo_usuario = "Admin"
    publicidad = False
    permisos_admin = True

usuario_vip = UsuariosVIP("006", "vip_special", "Laura", "Rodríguez")
usuario_admin = UsuariosAdmin("007", "admin_user", "Pedro", "Jiménez")

print("Usuario VIP:")
usuario_vip.muestra_datos()
print("Tipo:", usuario_vip.tipo_usuario)

print("\nUsuario Admin:")
usuario_admin.muestra_datos()
print("Tipo:", usuario_admin.tipo_usuario)
