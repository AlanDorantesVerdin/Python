""" Practica 24: Atributos obligatorios en clases de Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Clase sin atributos obligatorios
print("1. CLASE SIN ATRIBUTOS OBLIGATORIOS")

# Se crea la clase
class NinjaPrincipal:
    HP = 100
    resistencia = 50
    XP = 1

    def game_over(self):
        print('Game over')

# Se crea el objeto ninja a partir de la clase
ninja = NinjaPrincipal()

# Se crea el objeto ninja_enemigo a partir de la clase NinjaPrincipal
ninja_enemigo = NinjaPrincipal()

# Se le asigna un valor diferente del valor por defecto al atributo HP
ninja_enemigo.HP = 25
print("HP del ninja enemigo:", ninja_enemigo.HP)
print()

# 2. Problema: todos los ninjas son iguales al inicio
print("2. PROBLEMA: TODOS LOS NINJAS SON IGUALES")

ninja1 = NinjaPrincipal()
ninja2 = NinjaPrincipal()
ninja3 = NinjaPrincipal()

print("Ninja 1 - HP:", ninja1.HP, "Resistencia:", ninja1.resistencia)
print("Ninja 2 - HP:", ninja2.HP, "Resistencia:", ninja2.resistencia)
print("Ninja 3 - HP:", ninja3.HP, "Resistencia:", ninja3.resistencia)
print("Todos tienen los mismos valores por defecto")
print()

# 3. Clase con atributos obligatorios usando __init__
print("3. CLASE CON ATRIBUTOS OBLIGATORIOS")

class Ninjas:
    def __init__(self, hp, resistencia, xp, vidas):
        self.hp = hp
        self.resistencia = resistencia
        self.xp = xp
        self.vidas = vidas
        
    def game_over(self):
        print('Game over')

print("Clase Ninjas definida con atributos obligatorios")
print()

# 4. Error al crear objeto sin parámetros
print("4. ERROR AL CREAR OBJETO SIN PARÁMETROS")

# Intentar crear un ninja sin proporcionar los parámetros obligatorios genera error
try:
    ninja_error = Ninjas()  # Esto generará un error
except TypeError as e:
    print("Error capturado:", e)
print()

# 5. Creación correcta con parámetros obligatorios
print("5. CREACIÓN CORRECTA CON PARÁMETROS")

# Ahora debemos proporcionar todos los parámetros obligatorios
ninja_principal = Ninjas(100, 50, 1, 3)
print("Ninja principal creado correctamente:")
print("HP:", ninja_principal.hp)
print("Resistencia:", ninja_principal.resistencia)
print("XP:", ninja_principal.xp)
print("Vidas:", ninja_principal.vidas)
print()

# 6. Diferentes ninjas con diferentes características
print("6. DIFERENTES NINJAS CON DIFERENTES CARACTERÍSTICAS")

ninja_novato = Ninjas(50, 20, 1, 1)
ninja_veterano = Ninjas(150, 80, 25, 5)
ninja_jefe = Ninjas(300, 100, 50, 10)

print("Ninja novato - HP:", ninja_novato.hp, "XP:", ninja_novato.xp)
print("Ninja veterano - HP:", ninja_veterano.hp, "XP:", ninja_veterano.xp)
print("Ninja jefe - HP:", ninja_jefe.hp, "XP:", ninja_jefe.xp)
print()

# 7. Añadir atributos adicionales después de la creación
print("7. AÑADIR ATRIBUTOS ADICIONALES")

# Podemos añadir atributos que no están en __init__
ninja_principal.salto = True
ninja_principal.velocidad = 15
ninja_principal.arma = "Katana"

print("Atributos adicionales del ninja principal:")
print("Puede saltar:", ninja_principal.salto)
print("Velocidad:", ninja_principal.velocidad)
print("Arma:", ninja_principal.arma)
print()

# 8. Ventajas de los atributos obligatorios
print("8. VENTAJAS DE LOS ATRIBUTOS OBLIGATORIOS")

print("- Garantiza que todos los objetos tengan los datos necesarios")
print("- Evita errores por atributos faltantes")
print("- Hace el código más predecible y confiable")
print("- Permite crear objetos únicos desde el inicio")

# Ejemplo de uso en un método
ninja_principal.game_over()
ninja_novato.game_over()
