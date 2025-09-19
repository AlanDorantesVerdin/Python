""" Practica 23: El método __init__ y self de Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. Clase básica sin __init__
print("1. CLASE BÁSICA SIN __INIT__")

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

# 2. Problema con la clase sin __init__
print("2. PROBLEMA SIN __INIT__")

# Cada vez que creamos un ninja, tenemos que asignar valores manualmente
ninja_otro = NinjaPrincipal()
ninja_otro.HP = 75
ninja_otro.resistencia = 30
ninja_otro.XP = 5

print("HP del otro ninja:", ninja_otro.HP)
print("Resistencia del otro ninja:", ninja_otro.resistencia)
print("XP del otro ninja:", ninja_otro.XP)
print()

# 3. Clase con método __init__
print("3. CLASE CON MÉTODO __INIT__")

class Ninjas:
    def __init__(self, hp, resistencia, xp, vidas):
        self.hp = hp
        self.resistencia = resistencia
        self.xp = xp
        self.vidas = vidas
        
    def game_over(self):
        print('Game over')

print("Clase Ninjas definida con método __init__")
print()

# 4. Creando objetos con __init__
print("4. CREANDO OBJETOS CON __INIT__")

# Ahora podemos crear ninjas con valores específicos desde el inicio
ninja_principal = Ninjas(100, 50, 1, 3)
print("Ninja principal creado:")
print("HP:", ninja_principal.hp)
print("Resistencia:", ninja_principal.resistencia)
print("XP:", ninja_principal.xp)
print("Vidas:", ninja_principal.vidas)
print()

# 5. Múltiples objetos con diferentes valores
print("5. MÚLTIPLES OBJETOS CON DIFERENTES VALORES")

ninja_enemigo = Ninjas(25, 10, 1, 1)
ninja_jefe = Ninjas(200, 80, 10, 5)

print("Ninja enemigo - HP:", ninja_enemigo.hp, "Resistencia:", ninja_enemigo.resistencia)
print("Ninja jefe - HP:", ninja_jefe.hp, "Resistencia:", ninja_jefe.resistencia)
print()

# 6. Añadir atributos después de la creación
print("6. AÑADIR ATRIBUTOS DESPUÉS DE LA CREACIÓN")

# Podemos añadir nuevos atributos a un objeto específico
ninja_principal.salto = True
ninja_principal.velocidad = 15

print("Ninja principal puede saltar:", ninja_principal.salto)
print("Velocidad del ninja principal:", ninja_principal.velocidad)
print()

# 7. El parámetro self explicado
print("7. EL PARÁMETRO SELF")

class Guerrero:
    def __init__(self, nombre, fuerza):
        self.nombre = nombre  # self se refiere al objeto que se está creando
        self.fuerza = fuerza
        
    def atacar(self):
        print(f"{self.nombre} ataca con {self.fuerza} puntos de fuerza")

guerrero1 = Guerrero("Aragorn", 85)
guerrero2 = Guerrero("Legolas", 70)

guerrero1.atacar()  # self será guerrero1
guerrero2.atacar()  # self será guerrero2
print()

# 8. Métodos que modifican atributos
print("8. MÉTODOS QUE MODIFICAN ATRIBUTOS")

class Personaje:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida
        
    def recibir_dano(self, cantidad):
        self.vida -= cantidad
        print(f"{self.nombre} recibió {cantidad} de daño. Vida restante: {self.vida}")
        
    def curar(self, cantidad):
        self.vida += cantidad
        print(f"{self.nombre} se curó {cantidad} puntos. Vida actual: {self.vida}")

heroe = Personaje("Link", 100)
heroe.recibir_dano(30)
heroe.curar(15)
heroe.recibir_dano(50)
