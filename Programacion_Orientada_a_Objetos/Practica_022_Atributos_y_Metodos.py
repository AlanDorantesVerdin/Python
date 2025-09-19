""" Practica 22: Atributos y métodos en las clases con Python """
# Autor: Alan
# Fecha: 2025-09-18

# 1. ¿Qué son los atributos de clase?
print("1. ATRIBUTOS DE CLASE")

# Los atributos son variables que pertenecen a la clase y almacenan datos
# Se definen directamente dentro de la clase, fuera de cualquier método
class NinjaPrincipal:
    # Estos son atributos de clase - todos los objetos los compartirán
    hp = 100           # Puntos de vida
    resistencia = 50   # Puntos de resistencia  
    xp = 1            # Puntos de experiencia

print("Clase NinjaPrincipal definida con atributos: hp, resistencia, xp")
print()

# 2. Acceder a atributos desde objetos
print("2. ACCEDER A ATRIBUTOS")

# Creamos un objeto de la clase NinjaPrincipal
ninja = NinjaPrincipal()

# Accedemos a los atributos usando la notación punto
print("HP del ninja:", ninja.hp)
print("Resistencia del ninja:", ninja.resistencia)
print("XP del ninja:", ninja.xp)
print()

# 3. Modificar atributos de instancia
print("3. MODIFICAR ATRIBUTOS")

# Podemos cambiar el valor de los atributos de un objeto específico
print("HP inicial:", ninja.hp)
ninja.hp = 75  # Reducimos la vida del ninja
print("HP después de recibir daño:", ninja.hp)

# También podemos modificar otros atributos
ninja.resistencia = 30
ninja.xp = 5
print("Resistencia actualizada:", ninja.resistencia)
print("XP actualizada:", ninja.xp)
print()

# 4. ¿Qué son los métodos?
print("4. MÉTODOS DE CLASE")

# Los métodos son funciones que pertenecen a la clase
# Se definen usando 'def' dentro de la clase y siempre reciben 'self' como primer parámetro
class NinjaCompleto:
    hp = 100
    resistencia = 50
    xp = 1

    def game_over(self):
        """Método que se ejecuta cuando el ninja muere"""
        print("Game Over - El ninja ha sido derrotado")
        
    def mostrar_estado(self):
        """Método que muestra el estado actual del ninja"""
        print(f"Estado del ninja - HP: {self.hp}, Resistencia: {self.resistencia}, XP: {self.xp}")

print("Clase NinjaCompleto definida con métodos")
print()

# 5. Usar métodos
print("5. USAR MÉTODOS")

ninja_completo = NinjaCompleto()

# Llamamos al método para mostrar el estado inicial
ninja_completo.mostrar_estado()

# Simulamos que el ninja recibe daño
ninja_completo.hp = 0

# Verificamos si debe terminar el juego
if ninja_completo.hp == 0:
    ninja_completo.game_over()
print()

# 6. El parámetro 'self' explicado
print("6. EL PARÁMETRO 'self'")

# 'self' se refiere al objeto específico que está llamando al método
# Permite acceder a los atributos y métodos de esa instancia particular
class Guerrero:
    fuerza = 80
    defensa = 60
    
    def atacar(self):
        print(f"El guerrero ataca con {self.fuerza} puntos de fuerza")
        
    def defender(self):
        print(f"El guerrero se defiende con {self.defensa} puntos de defensa")

guerrero1 = Guerrero()
guerrero2 = Guerrero()

# Modificamos la fuerza de cada guerrero por separado
guerrero1.fuerza = 100
guerrero2.fuerza = 60

print("Guerrero 1:")
guerrero1.atacar()  # Usará fuerza = 100

print("Guerrero 2:")
guerrero2.atacar()  # Usará fuerza = 60
print()

# 7. Atributos vs métodos
print("7. DIFERENCIA ENTRE ATRIBUTOS Y MÉTODOS")

class Mago:
    mana = 100        # Atributo: almacena datos
    nivel = 1         # Atributo: almacena datos
    
    def lanzar_hechizo(self):  # Método: realiza acciones
        if self.mana >= 20:
            self.mana -= 20
            print(f"Hechizo lanzado. Mana restante: {self.mana}")
        else:
            print("No hay suficiente mana para lanzar el hechizo")

mago = Mago()
print("Mana inicial:", mago.mana)  # Accedemos al atributo
mago.lanzar_hechizo()              # Llamamos al método
mago.lanzar_hechizo()              # Llamamos al método otra vez
print()

# 8. Múltiples objetos con estados independientes
print("8. OBJETOS INDEPENDIENTES")

# Cada objeto mantiene su propio estado, aunque vengan de la misma clase
ninja_azul = NinjaCompleto()
ninja_rojo = NinjaCompleto()

# Modificamos cada ninja por separado
ninja_azul.hp = 80
ninja_azul.xp = 10

ninja_rojo.hp = 60
ninja_rojo.xp = 15

print("Estado del ninja azul:")
ninja_azul.mostrar_estado()

print("Estado del ninja rojo:")
ninja_rojo.mostrar_estado()
print()

# 9. Métodos que modifican atributos
print("9. MÉTODOS QUE MODIFICAN ATRIBUTOS")

class Personaje:
    hp = 100
    nivel = 1
    
    def recibir_dano(self, cantidad):
        """Reduce los HP del personaje"""
        self.hp -= cantidad
        print(f"Personaje recibió {cantidad} de daño. HP actual: {self.hp}")
        
    def subir_nivel(self):
        """Aumenta el nivel del personaje"""
        self.nivel += 1
        self.hp += 20  # Bonus de HP por subir de nivel
        print(f"¡Nivel subido! Nivel actual: {self.nivel}, HP: {self.hp}")

personaje = Personaje()
print("Estado inicial:")
print(f"HP: {personaje.hp}, Nivel: {personaje.nivel}")

personaje.recibir_dano(30)
personaje.subir_nivel()
personaje.recibir_dano(15)
