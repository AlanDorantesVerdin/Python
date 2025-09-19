""" Practica 25: Utilización de *args en las clases de Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Clase básica sin *args
print("1. CLASE BÁSICA SIN *ARGS")

class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

# Crear un usuario con los parámetros básicos
usuario1 = Usuarios("001", "PdePython", "Paula", "Bravo Rojas")
print("Usuario creado:", usuario1.alias)
print("Tipo de usuario:", usuario1.tipo_usuario)
print()

# 2. Modificar atributos de clase vs instancia
print("2. MODIFICAR ATRIBUTOS")

# Mostrar el tipo de usuario inicial
print("Tipo inicial:", usuario1.tipo_usuario)

# Cambiar el tipo de usuario para esta instancia específica
usuario1.tipo_usuario = "Premium"
print("Tipo después del cambio:", usuario1.tipo_usuario)

# El atributo de clase no cambia
print("Atributo de clase publicidad:", Usuarios.publicidad)
print()

# 3. Problema: ¿qué pasa si queremos más información?
print("3. PROBLEMA SIN *ARGS")

# Si queremos añadir más información, tendríamos que modificar __init__
# Por ejemplo: descripción, edad, país, etc.
# Esto haría el constructor muy largo y rígido
print("Sin *args, el constructor es rígido y limitado")
print()

# 4. Clase con *args
print("4. CLASE CON *ARGS")

class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos, *args):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos
        self.args = args  # Almacena argumentos adicionales en una tupla

print("Clase Usuarios redefinida con *args")
print()

# 5. Crear usuario con argumentos adicionales
print("5. CREAR USUARIO CON ARGUMENTOS ADICIONALES")

# Ahora podemos pasar información adicional
usuario1 = Usuarios("001", "PdePython", "Paula", "Bravo Rojas", 
                   "Persona estudiosa", "Amante del lenguaje de programación Python", "27")

print("Argumentos adicionales:", usuario1.args)
print("Cantidad de argumentos extra:", len(usuario1.args))
print()

# 6. Acceder a argumentos específicos
print("6. ACCEDER A ARGUMENTOS ESPECÍFICOS")

if len(usuario1.args) >= 1:
    print("Descripción:", usuario1.args[0])
if len(usuario1.args) >= 2:
    print("Intereses:", usuario1.args[1])
if len(usuario1.args) >= 3:
    print("Edad:", usuario1.args[2])
print()

# 7. Usuario con diferentes cantidades de argumentos
print("7. FLEXIBILIDAD DE *ARGS")

# Usuario con pocos argumentos extra
usuario2 = Usuarios("002", "CodeMaster", "Juan", "García", "Desarrollador")

# Usuario con muchos argumentos extra
usuario3 = Usuarios("003", "PyLover", "Ana", "López", 
                   "Estudiante", "Python", "25", "España", "Programación")

print("Usuario2 args:", usuario2.args)
print("Usuario3 args:", usuario3.args)
print()

# 8. Ventajas de usar *args
print("8. VENTAJAS DE *ARGS")

print("- Flexibilidad: permite argumentos variables")
print("- Extensibilidad: fácil añadir nueva información")
print("- Compatibilidad: funciona con pocos o muchos argumentos")
print("- Simplicidad: no necesita modificar el constructor constantemente")
