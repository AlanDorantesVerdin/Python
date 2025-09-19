""" Practica 27: Herencia de clases con Python - cómo utilizar super """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Herencia básica sin super()
print("1. HERENCIA BÁSICA SIN SUPER()")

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

# Subclase simple
class UsuariosPremium(Usuarios):
    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10

# Subclase de la subclase
class UsuariosPremiumPlus(UsuariosPremium):
    participacion_sorteos = 25

print("Clases definidas con herencia básica")
print()

# 2. Usar las clases heredadas
print("2. USAR LAS CLASES HEREDADAS")

usuario_premium = UsuariosPremium("001", "premium_user", "Ana", "García")
usuario_plus = UsuariosPremiumPlus("002", "plus_user", "Carlos", "López")

usuario_premium.muestra_datos()
print("Participación en sorteos:", usuario_premium.participacion_sorteos)

print()
usuario_plus.muestra_datos()
print("Participación en sorteos:", usuario_plus.participacion_sorteos)
print()

# 3. Problema: necesitamos __init__ personalizado
print("3. PROBLEMA: __INIT__ PERSONALIZADO")

# Si queremos añadir parámetros específicos en la subclase, necesitamos __init__
class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        # Problema: no se ejecuta el __init__ de la clase padre
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True

# Intentar crear usuario premium sin super()
try:
    usuario_problema = UsuariosPremium("003", "test_user", "Pedro", "Martín", 15, 100)
    usuario_problema.muestra_datos()  # Esto fallará
except AttributeError as e:
    print("Error capturado:", type(e).__name__, "-", e)
print()

# 4. Solución: usar super()
print("4. SOLUCIÓN: USAR SUPER()")

class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        # Primero asignamos los atributos específicos de esta clase
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        # Luego llamamos al __init__ de la clase padre con super()
        super().__init__(nid, alias, nombre, apellidos)

print("Clase UsuariosPremium redefinida con super()")
print()

# 5. Usar la clase con super()
print("5. USAR LA CLASE CON SUPER()")

usuario_premium = UsuariosPremium("004", "premium_super", "María", "Rodríguez", 20, 150)

# Ahora funciona correctamente
usuario_premium.muestra_datos()  # Método heredado funciona
print("Participación en sorteos:", usuario_premium.participacion_sorteos)
print("Puntos premios:", usuario_premium.puntos_premios)
print("Contenido premium:", usuario_premium.contenido_premium)
print()

# 6. Herencia múltiple con super()
print("6. HERENCIA MÚLTIPLE CON SUPER()")

class UsuariosPremiumPlus(UsuariosPremium):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios, descuento_especial):
        # Llamamos al __init__ de UsuariosPremium
        super().__init__(nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios)
        # Añadimos atributos específicos de esta clase
        self.descuento_especial = descuento_especial
        self.acceso_beta = True

usuario_plus = UsuariosPremiumPlus("005", "plus_super", "José", "Fernández", 30, 200, 25)

usuario_plus.muestra_datos()
print("Participación en sorteos:", usuario_plus.participacion_sorteos)
print("Puntos premios:", usuario_plus.puntos_premios)
print("Descuento especial:", usuario_plus.descuento_especial, "%")
print("Acceso beta:", usuario_plus.acceso_beta)
print()

# 7. Ventajas de super()
print("7. VENTAJAS DE SUPER()")

print("- Ejecuta el __init__ de la clase padre automáticamente")
print("- Mantiene la cadena de herencia correcta")
print("- Evita duplicar código de inicialización")
print("- Facilita el mantenimiento del código")
print("- Permite herencia múltiple sin problemas")
