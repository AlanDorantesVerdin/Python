""" Practica 28: Herencia de clases Python en diferentes archivos """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Concepto de herencia en diferentes archivos
print("1. HERENCIA EN DIFERENTES ARCHIVOS")

# En proyectos grandes, es común tener clases en archivos separados
# Esto permite mejor organización y reutilización del código
print("La herencia puede funcionar entre clases definidas en archivos diferentes")
print("Esto mejora la organización y modularidad del código")
print()

# 2. Simulación de archivo b.py (clase base)
print("2. CLASE BASE (ARCHIVO b.py)")

# Esta sería la clase base en un archivo llamado b.py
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

print("Clase Usuarios definida (simula archivo b.py)")
print()

# 3. Simulación de archivo c.py (primera subclase)
print("3. PRIMERA SUBCLASE (ARCHIVO c.py)")

# Esta sería una subclase en un archivo llamado c.py
# En el archivo real haría: import b
class UsuariosPremium(Usuarios):  # En el archivo real sería: class UsuariosPremium(b.Usuarios)
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        super().__init__(nid, alias, nombre, apellidos)

    def muestra_datos(self):
        super().muestra_datos()
        print("Tienes", self.puntos_premios, "puntos para canjear en premios.")
        print("Tienes", self.participacion_sorteos, "puntos para participar en sorteos.")

    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10

print("Clase UsuariosPremium definida (simula archivo c.py)")
print()

# 4. Simulación de archivo d.py (subclase de subclase)
print("4. SUBCLASE DE SUBCLASE (ARCHIVO d.py)")

# Esta sería una subclase de UsuariosPremium en un archivo llamado d.py
# En el archivo real haría: import c
class UsuariosPremiumPlus(UsuariosPremium):  # En el archivo real sería: class UsuariosPremiumPlus(c.UsuariosPremium)
    participacion_sorteos = 25

    def muestra_datos(self):
        super().muestra_datos()
        print("El tipo de usuario es:", self.tipo_usuario)

print("Clase UsuariosPremiumPlus definida (simula archivo d.py)")
print()

# 5. Usar las clases como si fueran importadas
print("5. USAR LAS CLASES IMPORTADAS")

# En el archivo principal haríamos:
# import b, import c, import d
# usuario1 = b.Usuarios(...)
# usuario2 = c.UsuariosPremium(...)
# usuario3 = d.UsuariosPremiumPlus(...)

usuario1 = Usuarios("001", "raulito43", "Raúl", "Fernández Gomila")
usuario2 = UsuariosPremium("002", "PdePython", "Paula", "Vega García", 10, 500)
usuario3 = UsuariosPremiumPlus("003", "BreakTheSystem", "Anonymous", "Anonymous Anonymous", 25, 1500)

print("Usuarios creados desde diferentes 'archivos'")
print()

# 6. Mostrar datos de cada usuario
print("6. DATOS DE CADA USUARIO")

print("DATOS USUARIO 1 - Usuarios")
usuario1.muestra_datos()

print("\nDATOS USUARIO 2 - UsuariosPremium")
usuario2.muestra_datos()

print("\nDATOS USUARIO 3 - UsuariosPremiumPlus")
usuario3.muestra_datos()
print()

# 7. Ventajas de la herencia en archivos separados
print("7. VENTAJAS DE ARCHIVOS SEPARADOS")

print("- Organización: cada clase en su propio archivo")
print("- Reutilización: importar solo las clases necesarias")
print("- Mantenimiento: cambios localizados en archivos específicos")
print("- Colaboración: diferentes desarrolladores pueden trabajar en archivos distintos")
print("- Modularidad: estructura clara del proyecto")
print()

# 8. Estructura típica de proyecto
print("8. ESTRUCTURA TÍPICA DE PROYECTO")

print("proyecto/")
print("├── main.py          # Archivo principal")
print("├── usuarios.py      # Clase base Usuarios")
print("├── premium.py       # Clase UsuariosPremium")
print("└── premium_plus.py  # Clase UsuariosPremiumPlus")
print()
print("En main.py:")
print("from usuarios import Usuarios")
print("from premium import UsuariosPremium")
print("from premium_plus import UsuariosPremiumPlus")
