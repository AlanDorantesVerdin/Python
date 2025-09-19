
"""
Guía completa de herencia en clases de Python para principiantes
Autor: Alan
Fecha: 2025-09-18
"""

# =============================================================================
# 1. INTRODUCCIÓN A LA HERENCIA: CONCEPTOS BÁSICOS
# =============================================================================
print("\n" + "="*80)
print("1. INTRODUCCIÓN A LA HERENCIA: CONCEPTOS BÁSICOS")
print("="*80 + "\n")

print("La herencia es un pilar fundamental de la Programación Orientada a Objetos (POO).")
print("Permite que una clase (clase hija o subclase) herede atributos y métodos de otra clase (clase padre o superclase).")
print("Esto promueve la reutilización de código y establece una relación 'es un tipo de'.\n")

# -----------------------------------------------------------------------------
# 1.1. CLASE BASE (SUPERCLASE)
# -----------------------------------------------------------------------------
print("--- 1.1. CLASE BASE (SUPERCLASE) ---\n")

class Ciudadano:
    """Clase base que representa a un ciudadano genérico."""
    def __init__(self, nombre, profesion):
        # Inicializador de la clase Ciudadano
        # self.nombre: Almacena el nombre del ciudadano.
        # self.profesion: Almacena la profesión del ciudadano.
        self.nombre = nombre
        self.profesion = profesion
        print(f"[INFO] Ciudadano '{self.nombre}' creado con profesión '{self.profesion}'.")

    def saludar(self):
        """Método para que el ciudadano salude."""
        # Este método imprime un saludo que incluye el nombre y la profesión.
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

# Creación de una instancia de la clase Ciudadano
print("Creando una instancia de Ciudadano...")
ciudadano_generico = Ciudadano("Julia", "informática")
ciudadano_generico.saludar()
print("\n" + "-"*40 + "\n")

# =============================================================================
# 2. HERENCIA SIMPLE: CREANDO UNA SUBCLASE
# =============================================================================
print("\n" + "="*80)
print("2. HERENCIA SIMPLE: CREANDO UNA SUBCLASE")
print("="*80 + "\n")

print("Ahora crearemos una subclase que herede de 'Ciudadano'.")
print("La subclase 'Medico' será un tipo específico de 'Ciudadano'.\n")

# -----------------------------------------------------------------------------
# 2.1. SUBCLASE SIN __init__ PROPIO
# -----------------------------------------------------------------------------
print("--- 2.1. SUBCLASE SIN __init__ PROPIO ---\n")

class Medico(Ciudadano):
    """Subclase Medico que hereda de Ciudadano. No define su propio __init__."""
    # Al no definir __init__, Medico hereda automáticamente el __init__ de Ciudadano.
    # Esto significa que al crear un Medico, se llamará al __init__ de Ciudadano.
    pass

# Creación de una instancia de Medico sin __init__ propio
print("Creando una instancia de Medico (sin __init__ propio)...")
# Intentamos crear un médico, pero necesitamos pasar los argumentos de Ciudadano.__init__
try:
    medico_sin_init = Medico("Raúl", "médico")
    medico_sin_init.saludar()
    print(f"[RESULTADO] Nombre: {medico_sin_init.nombre}, Profesión: {medico_sin_init.profesion}")
except TypeError as e:
    print(f"[ERROR] No se puede instanciar Medico sin los argumentos de Ciudadano: {e}")
    print("Esto ocurre porque Medico hereda el __init__ de Ciudadano y espera 'nombre' y 'profesion'.")
print("\n" + "-"*40 + "\n")

# -----------------------------------------------------------------------------
# 2.2. SUBCLASE CON __init__ Y USO DE super()
# -----------------------------------------------------------------------------
print("--- 2.2. SUBCLASE CON __init__ Y USO DE super() ---\n")

print("Es común que las subclases necesiten su propio inicializador (__init__).")
print("Para asegurar que la parte de la superclase se inicialice correctamente, usamos `super().__init__()`.\n")

class MedicoMejorado(Ciudadano):
    """Subclase Medico que hereda de Ciudadano y define su propio __init__.
    Usa super() para llamar al inicializador de la clase padre.
    """
    def __init__(self, nombre, especialidad):
        # Llamamos al constructor de la clase padre (Ciudadano) usando super().
        # Esto inicializa 'nombre' y 'profesion' (fijada a 'médico').
        super().__init__(nombre, "médico") # La profesión de un médico es siempre 'médico' en este ejemplo.
        self.especialidad = especialidad # Atributo específico de MedicoMejorado.
        print(f"[INFO] Médico '{self.nombre}' creado con especialidad '{self.especialidad}'.")

    def curar(self):
        """Método específico de la clase MedicoMejorado."""
        print(f"El Dr./Dra. {self.nombre} está curando pacientes en {self.especialidad}.")

# Creación de una instancia de MedicoMejorado
print("Creando una instancia de MedicoMejorado...")
medico_con_super = MedicoMejorado("Ana", "Cardiología")
medico_con_super.saludar() # Método heredado de Ciudadano
medico_con_super.curar()   # Método propio de MedicoMejorado
print(f"[RESULTADO] Nombre: {medico_con_super.nombre}, Profesión: {medico_con_super.profesion}, Especialidad: {medico_con_super.especialidad}")
print("\n" + "-"*40 + "\n")

# =============================================================================
# 3. SOBREESCRITURA DE MÉTODOS
# =============================================================================
print("\n" + "="*80)
print("3. SOBREESCRITURA DE MÉTODOS")
print("="*80 + "\n")

print("Las subclases pueden modificar o 'sobreescribir' métodos heredados de la superclase.")
print("Esto permite un comportamiento específico para la subclase manteniendo la misma interfaz del método.\n")

class Policia(Ciudadano):
    """Subclase Policia que hereda de Ciudadano y sobreescribe el método saludar."""
    def __init__(self, nombre, rango):
        super().__init__(nombre, "policía") # Profesión fijada a 'policía'
        self.rango = rango
        print(f"[INFO] Policía '{self.nombre}' creado con rango '{self.rango}'.")

    def saludar(self):
        """Método saludar sobreescrito para la clase Policia."""
        # Aquí, el policía saluda de una manera más formal.
        print(f"¡Alto! Soy el/la {self.rango} {self.nombre}. Mi deber es proteger.")

    def patrullar(self):
        """Método específico de la clase Policia."""
        print(f"El/La {self.rango} {self.nombre} está patrullando la ciudad.")

# Creación de instancias y demostración de sobreescritura
print("Creando instancias de Ciudadano, MedicoMejorado y Policia...")
ciudadano_base = Ciudadano("Carlos", "ingeniero")
medico_especialista = MedicoMejorado("Elena", "Pediatría")
policia_oficial = Policia("David", "Oficial")

print("\nDemostrando el método 'saludar' para cada tipo de ciudadano:")
ciudadano_base.saludar()
medico_especialista.saludar() # Hereda el saludar de Ciudadano
policia_oficial.saludar()     # Usa su propio saludar sobreescrito

print("\nDemostrando métodos específicos:")
medico_especialista.curar()
policia_oficial.patrullar()
print("\n" + "-"*40 + "\n")

# =============================================================================
# 4. COMPROBACIÓN DE TIPO Y RELACIONES DE HERENCIA
# =============================================================================
print("\n" + "="*80)
print("4. COMPROBACIÓN DE TIPO Y RELACIONES DE HERENCIA")
print("="*80 + "\n")

print("Python ofrece funciones para verificar la relación entre objetos y clases.\n")

# -----------------------------------------------------------------------------
# 4.1. isinstance() y issubclass()
# -----------------------------------------------------------------------------
print("--- 4.1. isinstance() y issubclass() ---\n")

print("`isinstance(objeto, Clase)`: Comprueba si un objeto es una instancia de una clase o de una subclase de ella.")
print("`issubclass(Subclase, Superclase)`: Comprueba si una clase es subclase de otra.\n")

print(f"¿'{ciudadano_base.nombre}' es una instancia de Ciudadano? {isinstance(ciudadano_base, Ciudadano)}")
print(f"¿'{medico_especialista.nombre}' es una instancia de MedicoMejorado? {isinstance(medico_especialista, MedicoMejorado)}")
print(f"¿'{medico_especialista.nombre}' es una instancia de Ciudadano? {isinstance(medico_especialista, Ciudadano)}") # True, porque MedicoMejorado hereda de Ciudadano
print(f"¿'{policia_oficial.nombre}' es una instancia de Policia? {isinstance(policia_oficial, Policia)}")
print(f"¿'{policia_oficial.nombre}' es una instancia de Ciudadano? {isinstance(policia_oficial, Ciudadano)}") # True, porque Policia hereda de Ciudadano
print(f"¿'{ciudadano_base.nombre}' es una instancia de MedicoMejorado? {isinstance(ciudadano_base, MedicoMejorado)}") # False

print(f"\n¿MedicoMejorado es subclase de Ciudadano? {issubclass(MedicoMejorado, Ciudadano)}")
print(f"¿Policia es subclase de Ciudadano? {issubclass(Policia, Ciudadano)}")
print(f"¿Ciudadano es subclase de MedicoMejorado? {issubclass(Ciudadano, MedicoMejorado)}") # False
print(f"¿MedicoMejorado es subclase de object? {issubclass(MedicoMejorado, object)}") # Todas las clases heredan implícitamente de object
print("\n" + "-"*40 + "\n")

# =============================================================================
# 5. HERENCIA MÚLTIPLE (AVANZADO)
# =============================================================================
print("\n" + "="*80)
print("5. HERENCIA MÚLTIPLE (AVANZADO)")
print("="*80 + "\n")

print("Python permite que una clase herede de múltiples clases padre.")
print("Esto puede ser complejo y debe usarse con precaución para evitar problemas como el 'diamante de la muerte'.\n")

# -----------------------------------------------------------------------------
# 5.1. EJEMPLO BÁSICO DE HERENCIA MÚLTIPLE
# -----------------------------------------------------------------------------
print("--- 5.1. EJEMPLO BÁSICO DE HERENCIA MÚLTIPLE ---\n")

class Artista:
    """Clase para representar a un artista."""
    def __init__(self, nombre_artistico):
        self.nombre_artistico = nombre_artistico
        print(f"[INFO] Artista '{self.nombre_artistico}' creado.")

    def crear_arte(self):
        print(f"{self.nombre_artistico} está creando una obra de arte.")

class MedicoArtista(MedicoMejorado, Artista):
    """Clase que hereda de MedicoMejorado y Artista (herencia múltiple)."""
    def __init__(self, nombre, especialidad, nombre_artistico, genero_arte):
        # Llamamos a los constructores de ambas clases padre.
        # Es crucial entender el Orden de Resolución de Métodos (MRO) aquí.
        super().__init__(nombre, especialidad) # Llama a MedicoMejorado.__init__ (que a su vez llama a Ciudadano.__init__)
        Artista.__init__(self, nombre_artistico) # Llamada explícita al __init__ de Artista
        self.genero_arte = genero_arte
        print(f"[INFO] MedicoArtista '{self.nombre}' (Artista: '{self.nombre_artistico}') creado.")

    def diagnosticar_y_crear(self):
        print(f"El Dr./Dra. {self.nombre} diagnostica y luego se relaja creando {self.genero_arte}.")

# Creación de una instancia de MedicoArtista
print("Creando una instancia de MedicoArtista...")
medico_pintor = MedicoArtista("Sofía", "Dermatología", "Pincel Mágico", "Pintura Abstracta")

medico_pintor.saludar()      # Heredado de Ciudadano (vía MedicoMejorado)
medico_pintor.curar()        # Heredado de MedicoMejorado
medico_pintor.crear_arte()   # Heredado de Artista
medico_pintor.diagnosticar_y_crear() # Propio de MedicoArtista

print(f"[RESULTADO] Nombre: {medico_pintor.nombre}, Profesión: {medico_pintor.profesion}, Especialidad: {medico_pintor.especialidad}, Nombre Artístico: {medico_pintor.nombre_artistico}, Género de Arte: {medico_pintor.genero_arte}")
print("\n" + "-"*40 + "\n")

# -----------------------------------------------------------------------------
# 5.2. ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO)
# -----------------------------------------------------------------------------
print("--- 5.2. ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO) ---\n")

print("El MRO es el orden en que Python busca métodos y atributos en una jerarquía de herencia, especialmente con herencia múltiple.")
print("Se puede inspeccionar usando `Clase.mro()` o `help(Clase)`.\n")

print("MRO para Ciudadano:", Ciudadano.mro())
print("MRO para MedicoMejorado:", MedicoMejorado.mro())
print("MRO para Artista:", Artista.mro())
print("MRO para MedicoArtista:", MedicoArtista.mro())

print("\n[EXPLICACIÓN] El MRO sigue un algoritmo C3 que asegura un orden lineal y consistente.")
print("En MedicoArtista, el orden es: MedicoArtista -> MedicoMejorado -> Ciudadano -> Artista -> object.")
print("Esto significa que si un método existe en MedicoMejorado y Artista, el de MedicoMejorado será llamado primero si se usa `super()` sin argumentos en MedicoArtista.")
print("Por eso, en el `__init__` de MedicoArtista, llamamos explícitamente a `Artista.__init__(self, ...)` para asegurar que ambos inicializadores se ejecuten.\n")
print("\n" + "-"*40 + "\n")

# =============================================================================
# 6. ATRIBUTOS Y MÉTODOS PROTEGIDOS Y PRIVADOS (CONVENCIÓN)
# =============================================================================
print("\n" + "="*80)
print("6. ATRIBUTOS Y MÉTODOS PROTEGIDOS Y PRIVADOS (CONVENCIÓN)")
print("="*80 + "\n")

print("Python no tiene modificadores de acceso estrictos como `public`, `protected` o `private`.")
print("Sin embargo, usa convenciones para indicar la intención del desarrollador.\n")

# -----------------------------------------------------------------------------
# 6.1. ATRIBUTOS PROTEGIDOS (CONVENCIÓN: _nombre)
# -----------------------------------------------------------------------------
print("--- 6.1. ATRIBUTOS PROTEGIDOS (CONVENCIÓN: _nombre) ---\n")

class Empleado(Ciudadano):
    """Clase Empleado con un atributo 'protegido' por convención."""
    def __init__(self, nombre, profesion, salario):
        super().__init__(nombre, profesion)
        self._salario = salario # Convención para atributo protegido
        print(f"[INFO] Empleado '{self.nombre}' creado con salario (protegido) {self._salario}.")

    def _calcular_impuestos(self):
        """Método 'protegido' por convención."""
        return self._salario * 0.15

    def mostrar_salario_neto(self):
        impuestos = self._calcular_impuestos()
        salario_neto = self._salario - impuestos
        print(f"El salario neto de {self.nombre} es: {salario_neto:.2f} (Salario bruto: {self._salario}, Impuestos: {impuestos:.2f})")

# Acceso a atributos protegidos
print("Creando una instancia de Empleado...")
empleado1 = Empleado("Juan", "Desarrollador", 50000)
empleado1.mostrar_salario_neto()

print(f"[ACCESO DIRECTO] Salario bruto (atributo protegido): {empleado1._salario}")
print("[ADVERTENCIA] Aunque se puede acceder directamente, la convención indica que no debería hacerse fuera de la clase o subclases.\n")
print("\n" + "-"*40 + "\n")

# -----------------------------------------------------------------------------
# 6.2. ATRIBUTOS PRIVADOS (CONVENCIÓN: __nombre)
# -----------------------------------------------------------------------------
print("--- 6.2. ATRIBUTOS PRIVADOS (CONVENCIÓN: __nombre) ---\n")

print("Los atributos con doble guion bajo (`__`) al inicio son 'name-mangled' por Python.")
print("Esto hace que sea más difícil acceder a ellos directamente desde fuera de la clase, pero no imposible.\n")

class CuentaBancaria:
    """Clase con un atributo 'privado' por convención y name-mangling."""
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.__saldo = saldo_inicial # Atributo 'privado'
        print(f"[INFO] Cuenta de '{self.titular}' creada con saldo inicial: {self.__saldo}.")

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito de {cantidad:.2f} realizado. Nuevo saldo: {self.__saldo:.2f}")
        else:
            print("[ERROR] La cantidad a depositar debe ser positiva.")

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro de {cantidad:.2f} realizado. Nuevo saldo: {self.__saldo:.2f}")
        else:
            print("[ERROR] Cantidad de retiro inválida o saldo insuficiente.")

    def obtener_saldo(self):
        return self.__saldo

# Creación de una instancia de CuentaBancaria
print("Creando una instancia de CuentaBancaria...")
cuenta = CuentaBancaria("María", 1000)
cuenta.depositar(200)
cuenta.retirar(150)
print(f"Saldo actual de {cuenta.titular}: {cuenta.obtener_saldo():.2f}")

print("\nIntentando acceder al atributo '__saldo' directamente:")
try:
    print(f"Acceso directo a __saldo: {cuenta.__saldo}")
except AttributeError as e:
    print(f"[ERROR] No se puede acceder directamente a __saldo: {e}")
    print("Python ha 'name-mangled' el atributo, cambiándole el nombre a '_CuentaBancaria__saldo'.")

print(f"Acceso a través de name-mangling: {cuenta._CuentaBancaria__saldo:.2f}")
print("[ADVERTENCIA] Aunque es posible, acceder a atributos privados de esta forma rompe el encapsulamiento.\n")
print("\n" + "-"*40 + "\n")

# =============================================================================
# 7. CLASES ABSTRACTAS E INTERFACES (AVANZADO)
# =============================================================================
print("\n" + "="*80)
print("7. CLASES ABSTRACTAS E INTERFACES (AVANZADO)")
print("="*80 + "\n")

print("Python no tiene clases abstractas o interfaces nativas como otros lenguajes, pero se pueden simular.")
print("El módulo `abc` (Abstract Base Classes) permite definir clases con métodos abstractos que deben ser implementados por las subclases.\n")

# -----------------------------------------------------------------------------
# 7.1. DEFINIENDO UNA CLASE BASE ABSTRACTA (ABC)
# -----------------------------------------------------------------------------
print("--- 7.1. DEFINIENDO UNA CLASE BASE ABSTRACTA (ABC) ---\n")

from abc import ABC, abstractmethod

class FormaGeometrica(ABC):
    """Clase base abstracta para formas geométricas."""
    def __init__(self, nombre):
        self.nombre = nombre
        print(f"[INFO] Forma geométrica '{self.nombre}' creada (abstracta).")

    @abstractmethod
    def area(self):
        """Método abstracto para calcular el área. Debe ser implementado por subclases."""
        pass

    @abstractmethod
    def perimetro(self):
        """Método abstracto para calcular el perímetro. Debe ser implementado por subclases."""
        pass

    def describir(self):
        """Método concreto que puede ser heredado o sobreescrito."""
        print(f"Esta es una forma geométrica: {self.nombre}.")

# Intentar instanciar una clase abstracta
print("Intentando instanciar FormaGeometrica (clase abstracta)...")
try:
    forma = FormaGeometrica("Genérica")
except TypeError as e:
    print(f"[ERROR] No se puede instanciar una clase abstracta directamente: {e}")
    print("Las clases abstractas están diseñadas para ser heredadas, no instanciadas.\n")
print("\n" + "-"*40 + "\n")

# -----------------------------------------------------------------------------
# 7.2. IMPLEMENTANDO UNA SUBCLASE CONCRETA
# -----------------------------------------------------------------------------
print("--- 7.2. IMPLEMENTANDO UNA SUBCLASE CONCRETA ---\n")

class Circulo(FormaGeometrica):
    """Subclase concreta de FormaGeometrica que implementa los métodos abstractos."""
    import math # Importar math para pi

    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = radio
        print(f"[INFO] Círculo creado con radio {self.radio}.")

    def area(self):
        """Implementación del método abstracto area para Círculo."""
        return self.math.pi * (self.radio ** 2)

    def perimetro(self):
        """Implementación del método abstracto perimetro para Círculo."""
        return 2 * self.math.pi * self.radio

# Creación de una instancia de Circulo
print("Creando una instancia de Círculo...")
circulo1 = Circulo(5)
circulo1.describir()
print(f"Área del {circulo1.nombre}: {circulo1.area():.2f}")
print(f"Perímetro del {circulo1.nombre}: {circulo1.perimetro():.2f}")

print("\n[EXPLICACIÓN] Si una subclase de una ABC no implementa todos los métodos abstractos, también será abstracta y no podrá ser instanciada.\n")
print("\n" + "-"*40 + "\n")

# =============================================================================
# 8. FUNCIONALIDADES EXTRA: MIXINS Y COMPOSICIÓN
# =============================================================================
print("\n" + "="*80)
print("8. FUNCIONALIDADES EXTRA: MIXINS Y COMPOSICIÓN")
print("="*80 + "\n")

print("Además de la herencia tradicional, Python permite patrones de diseño como Mixins y Composición para reutilizar código.\n")

# -----------------------------------------------------------------------------
# 8.1. MIXINS: REUTILIZACIÓN DE COMPORTAMIENTO
# -----------------------------------------------------------------------------
print("--- 8.1. MIXINS: REUTILIZACIÓN DE COMPORTAMIENTO ---\n")

print("Un Mixin es una clase que proporciona funcionalidad específica para ser 'mezclada' con otras clases.")
print("No están diseñados para ser instanciados por sí mismos, sino para extender el comportamiento de otras clases.\n")

class LoggableMixin:
    """Mixin que añade funcionalidad de registro (logging) a una clase."""
    def log_mensaje(self, mensaje):
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[LOG {timestamp}] {self.__class__.__name__}: {mensaje}")

class NotificableMixin:
    """Mixin que añade funcionalidad de notificación."""
    def enviar_notificacion(self, mensaje):
        print(f"[NOTIFICACIÓN] Enviando a {self.__class__.__name__}: {mensaje}")

class Usuario(Ciudadano, LoggableMixin, NotificableMixin):
    """Clase Usuario que hereda de Ciudadano y usa los Mixins."""
    def __init__(self, nombre, profesion, email):
        super().__init__(nombre, profesion)
        self.email = email
        self.log_mensaje(f"Usuario '{self.nombre}' creado con email: {self.email}")

    def realizar_accion(self, accion):
        self.log_mensaje(f"Realizando acción: {accion}")
        self.enviar_notificacion(f"Acción '{accion}' completada por {self.nombre}.")

# Creación de una instancia de Usuario con Mixins
print("Creando una instancia de Usuario con Mixins...")
usuario_con_mixins = Usuario("Pedro", "Analista", "pedro@ejemplo.com")
usuario_con_mixins.saludar()
usuario_con_mixins.realizar_accion("Generar Reporte")
print("\n" + "-"*40 + "\n")

# -----------------------------------------------------------------------------
# 8.2. COMPOSICIÓN: 'TIENE UN' EN LUGAR DE 'ES UN'
# -----------------------------------------------------------------------------
print("--- 8.2. COMPOSICIÓN: 'TIENE UN' EN LUGAR DE 'ES UN' ---\n")

print("La composición es una alternativa a la herencia para reutilizar código.")
print("En lugar de heredar, una clase 'tiene un' objeto de otra clase como uno de sus atributos.\n")

class Motor:
    """Clase que representa un motor."""
    def __init__(self, tipo):
        self.tipo = tipo
        print(f"[INFO] Motor de tipo '{self.tipo}' creado.")

    def arrancar(self):
        print(f"El motor {self.tipo} ha arrancado.")

    def detener(self):
        print(f"El motor {self.tipo} se ha detenido.")

class Coche:
    """Clase Coche que usa composición con un objeto Motor."""
    def __init__(self, marca, modelo, tipo_motor):
        self.marca = marca
        self.modelo = modelo
        self.motor = Motor(tipo_motor) # Composición: un Coche 'tiene un' Motor
        print(f"[INFO] Coche '{self.marca} {self.modelo}' creado con motor '{self.motor.tipo}'.")

    def conducir(self):
        print(f"El {self.marca} {self.modelo} está siendo conducido.")
        self.motor.arrancar() # Delegamos la acción al objeto Motor

    def estacionar(self):
        print(f"El {self.marca} {self.modelo} está estacionado.")
        self.motor.detener()

# Creación de una instancia de Coche con composición
print("Creando una instancia de Coche con composición...")
coche_deportivo = Coche("Ferrari", "488", "V8")
coche_deportivo.conducir()
coche_deportivo.estacionar()

print("\n[EXPLICACIÓN] La composición a menudo es preferible a la herencia múltiple cuando la relación no es estrictamente 'es un tipo de'.")
print("Un coche 'tiene un' motor, no 'es un' motor. Esto reduce la complejidad y mejora la flexibilidad.\n")
print("\n" + "-"*40 + "\n")

# =============================================================================
# FIN DE LA GUÍA
# =============================================================================
print("\n" + "="*80)
print("FIN DE LA GUÍA DE HERENCIA EN PYTHON")
print("="*80 + "\n")
print("Esperamos que esta guía te haya proporcionado una comprensión clara de la herencia y conceptos relacionados en Python.")

