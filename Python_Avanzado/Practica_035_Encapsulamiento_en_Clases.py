"""
Guía Completa de Encapsulamiento en Clases de Python para Principiantes

Este script explora en detalle el concepto de encapsulamiento en Python, una de las
piedras angulares de la Programación Orientada a Objetos (POO). A través de ejemplos
prácticos y explicaciones claras, se demuestra cómo controlar el acceso a los
atributos y métodos de una clase, utilizando convenciones de nombres para indicar
miembros públicos, protegidos y privados.

Autor: Alan
Fecha: 2025-09-18
"""

# =============================================================================
# SECCIÓN 1: INTRODUCCIÓN AL ENCAPSULAMIENTO Y NIVELES DE ACCESO
# =============================================================================

print("=============================================================================")
print("SECCIÓN 1: INTRODUCCIÓN AL ENCAPSULAMIENTO Y NIVELES DE ACCESO")
print("=============================================================================")

print("\nEl encapsulamiento es un principio fundamental de la POO que permite ocultar")
print("los detalles internos de un objeto y exponer solo lo necesario. En Python,")
print("el encapsulamiento se logra mediante convenciones de nombres, ya que no")
print("existe un modificador de acceso estricto como en otros lenguajes.")

print("\nExisten tres niveles de acceso por convención:")
print("1. Público: Accesible desde cualquier lugar (sin prefijo).")
print("2. Protegido: Sugiere que solo debe accederse desde la clase y sus subclases (prefijo con un guion bajo: _).")
print("3. Privado: Sugiere que solo debe accederse desde la clase (prefijo con doble guion bajo: __).")

# -----------------------------------------------------------------------------
# SECCIÓN 1.1: ATRIBUTOS PÚBLICOS, PROTEGIDOS Y PRIVADOS
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 1.1: ATRIBUTOS PÚBLICOS, PROTEGIDOS Y PRIVADOS")
print("-----------------------------------------------------------------------------")

class Usuario:
    """
    Clase Usuario para demostrar los diferentes niveles de acceso a atributos.
    """
    def __init__(self, id_usuario, nombre, apellidos):
        # Atributo público: accesible directamente desde fuera de la clase.
        self.id = id_usuario
        print(f"  [INFO] Atributo público 'id' inicializado a: {self.id}")

        # Atributo protegido: por convención, no debe ser accedido directamente
        # desde fuera de la clase, pero es posible. Sugiere uso interno o por subclases.
        self._nombre = nombre
        print(f"  [INFO] Atributo protegido '_nombre' inicializado a: {self._nombre}")

        # Atributo privado: Python realiza un "name mangling" para dificultar
        # el acceso directo desde fuera de la clase. Se transforma a _Clase__atributo.
        self.__apellidos = apellidos
        print(f"  [INFO] Atributo privado '__apellidos' inicializado a: {self.__apellidos}")

print("\nCreando una instancia de Usuario para explorar sus atributos...")
usuario_1 = Usuario(1, "Enrique", "Barros Fernández")
print("\n")

print("--- Acceso a atributos ---")

# Acceso a un atributo público
print(f"1. Accediendo al atributo público 'id': {usuario_1.id}")
print("   [NOTA] El atributo 'id' es público y se accede sin problemas.")

# Acceso a un atributo protegido
print(f"2. Accediendo al atributo protegido '_nombre': {usuario_1._nombre}")
print("   [NOTA] El atributo '_nombre' es protegido. Aunque se puede acceder,")
print("   la convención sugiere no hacerlo directamente desde fuera de la clase.")

# Intento de acceso a un atributo privado (esto generará un AttributeError) - Manejo de errores educativo
print("\n3. Intentando acceder al atributo privado '__apellidos' directamente...")
try:
    print(usuario_1.__apellidos)
except AttributeError as e:
    print(f"   [ERROR] No se puede acceder directamente a '__apellidos': {e}")
    print("   [NOTA] Python renombra los atributos privados para evitar el acceso directo.")
    print("   Para ver el nombre real, podemos usar dir().")

print("\n--- Demostración de Name Mangling para atributos privados ---")
print("Usando dir() para inspeccionar los atributos de la instancia:")
print(f"Atributos de usuario_1: {dir(usuario_1)}")
print("   [OBSERVACIÓN] Notarás un atributo como '_Usuario__apellidos'.")
print("   Este es el nombre real del atributo privado después del 

name mangling.")

# Acceso al atributo privado usando el nombre "mangled"
print(f"\n4. Accediendo al atributo privado 
   usando el nombre mangled 
   ("_Usuario__apellidos"): {usuario_1._Usuario__apellidos}")
print("   [NOTA] Aunque es posible, acceder de esta forma rompe el encapsulamiento.")
print("   No es una práctica recomendada y debe evitarse.")

print("\n")

# =============================================================================
# SECCIÓN 2: MÉTODOS PROTEGIDOS Y PRIVADOS
# =============================================================================

print("=============================================================================")
print("SECCIÓN 2: MÉTODOS PROTEGIDOS Y PRIVADOS")
print("=============================================================================")

print("\nAl igual que con los atributos, los métodos también pueden ser públicos,")
print("protegidos o privados mediante las mismas convenciones de nombres.")

# -----------------------------------------------------------------------------
# SECCIÓN 2.1: MÉTODO PRIVADO Y ACCESO INTERNO
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 2.1: MÉTODO PRIVADO Y ACCESO INTERNO")
print("-----------------------------------------------------------------------------")

class Persona:
    """
    Clase Persona para demostrar el uso de métodos privados.
    """
    def __init__(self, nombre, edad, altura_cm):
        self.nombre = nombre
        self.edad = edad
        self.altura_cm = altura_cm
        print(f"  [INFO] Persona {self.nombre} creada con {self.edad} años y {self.altura_cm} cm.")

    # Método privado: solo debe ser llamado desde dentro de la clase.
    def __calcular_altura_metros(self):
        """
        Calcula la altura en metros a partir de la altura en centímetros.
        Este método es un detalle de implementación interna.
        """
        print(f"  [DEBUG] Calculando altura en metros para {self.nombre}...")
        return self.altura_cm / 100
    
    # Método público: expone una funcionalidad que internamente usa el método privado.
    def obtener_altura_metros(self):
        """
        Método público para obtener y mostrar la altura de la persona en metros.
        """
        print(f"  [INFO] Solicitando altura en metros para {self.nombre}.")
        altura_metros = self.__calcular_altura_metros() # Llamada interna al método privado
        print(f"La altura de {self.nombre} es de {altura_metros:.2f} metros.")
        return altura_metros

print("\nCreando una instancia de Persona...")
persona = Persona("Ana", 30, 170)

print("\n--- Uso del método público que invoca un método privado ---")
persona.obtener_altura_metros()
print("   [NOTA] El usuario interactúa con 'obtener_altura_metros', sin saber")
print("   cómo se realiza el cálculo interno (encapsulamiento en acción).")

print("\n--- Intento de acceso directo a un método privado (manejo de errores) ---")
print("Intentando llamar directamente a __calcular_altura_metros()...")
try:
    persona.__calcular_altura_metros()
except AttributeError as e:
    print(f"   [ERROR] No se puede llamar directamente a __calcular_altura_metros(): {e}")
    print("   [NOTA] Al igual que con los atributos, Python aplica name mangling a los métodos privados.")
    print("   Esto refuerza la idea de que son detalles de implementación interna.")

print("\n")

# =============================================================================
# SECCIÓN 3: PROPIEDADES (GETTERS Y SETTERS) PARA UN ENCAPSULAMIENTO CONTROLADO
# =============================================================================

print("=============================================================================")
print("SECCIÓN 3: PROPIEDADES (GETTERS Y SETTERS) PARA UN ENCAPSULAMIENTO CONTROLADO")
print("=============================================================================")

print("\nLas propiedades en Python ofrecen una forma "Pythonica" de implementar")
print("getters y setters, permitiendo controlar el acceso y la modificación de")
print("atributos sin romper la interfaz pública de la clase.")

# -----------------------------------------------------------------------------
# SECCIÓN 3.1: IMPLEMENTACIÓN BÁSICA DE GETTERS Y SETTERS
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 3.1: IMPLEMENTACIÓN BÁSICA DE GETTERS Y SETTERS")
print("-----------------------------------------------------------------------------")

class Producto:
    """
    Clase Producto que utiliza getters y setters para controlar el acceso al precio.
    """
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = 0 # Inicializamos con un valor seguro
        self.establecer_precio(precio) # Usamos el setter para validar el precio inicial
        print(f"  [INFO] Producto '{self.nombre}' creado con precio inicial: {self.obtener_precio()}€")

    # Getter para el precio
    def obtener_precio(self):
        """
        Devuelve el precio actual del producto.
        """
        print(f"  [DEBUG] Obteniendo precio de '{self.nombre}'.")
        return self.__precio
    
    # Setter para el precio con validación
    def establecer_precio(self, nuevo_precio):
        """
        Establece un nuevo precio para el producto, con validación.
        El precio debe ser un número positivo.
        """
        print(f"  [DEBUG] Intentando establecer precio para '{self.nombre}' a {nuevo_precio}.")
        if isinstance(nuevo_precio, (int, float)) and nuevo_precio >= 0:
            self.__precio = nuevo_precio
            print(f"  [INFO] Precio de '{self.nombre}' actualizado a {self.__precio}€.")
        else:
            print(f"  [ADVERTENCIA] Precio inválido: {nuevo_precio}. El precio debe ser un número positivo.")
            print(f"  [INFO] El precio de '{self.nombre}' se mantiene en {self.__precio}€.")

print("\nCreando una instancia de Producto...")
producto_1 = Producto("Libro de Python", 29.99)

print("\n--- Acceso y modificación de precio usando getters y setters ---")
print(f"Precio actual del {producto_1.nombre}: {producto_1.obtener_precio()}€")

print("\nIntentando establecer un precio inválido...")
producto_1.establecer_precio(-10)
print(f"Precio después de intento inválido: {producto_1.obtener_precio()}€")

print("\nEstableciendo un precio válido...")
producto_1.establecer_precio(35.50)
print(f"Precio final del {producto_1.nombre}: {producto_1.obtener_precio()}€")

print("\n")

# -----------------------------------------------------------------------------
# SECCIÓN 3.2: USO DEL DECORADOR @property PARA MEJORAR GETTERS Y SETTERS
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 3.2: USO DEL DECORADOR @property PARA MEJORAR GETTERS Y SETTERS")
print("-----------------------------------------------------------------------------")

print("\nEl decorador @property permite acceder a métodos como si fueran atributos,")
print("haciendo el código más legible y "Pythonico".")

class Coche:
    """
    Clase Coche que utiliza @property para gestionar la velocidad máxima.
    """
    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.__velocidad_maxima = 0 # Atributo privado
        self.velocidad_maxima = velocidad_maxima # Usa el setter de la propiedad
        print(f"  [INFO] Coche {self.marca} {self.modelo} creado con velocidad máxima: {self.velocidad_maxima} km/h.")

    @property
    def velocidad_maxima(self):
        """
        Getter para la velocidad máxima. Permite leer el atributo privado.
        """
        print(f"  [DEBUG] Accediendo a la velocidad máxima de {self.marca} {self.modelo}.")
        return self.__velocidad_maxima

    @velocidad_maxima.setter
    def velocidad_maxima(self, nueva_velocidad):
        """
        Setter para la velocidad máxima con validación.
        La velocidad debe ser un número entre 50 y 300 km/h.
        """
        print(f"  [DEBUG] Intentando establecer velocidad máxima para {self.marca} {self.modelo} a {nueva_velocidad}.")
        if 50 <= nueva_velocidad <= 300:
            self.__velocidad_maxima = nueva_velocidad
            print(f"  [INFO] Velocidad máxima de {self.marca} {self.modelo} actualizada a {self.__velocidad_maxima} km/h.")
        else:
            print(f"  [ADVERTENCIA] Velocidad inválida: {nueva_velocidad}. Debe estar entre 50 y 300 km/h.")
            print(f"  [INFO] La velocidad máxima de {self.marca} {self.modelo} se mantiene en {self.__velocidad_maxima} km/h.")

print("\nCreando una instancia de Coche...")
coche_1 = Coche("Toyota", "Corolla", 180)

print("\n--- Acceso y modificación de velocidad máxima usando @property ---")
print(f"Velocidad máxima del {coche_1.marca} {coche_1.modelo}: {coche_1.velocidad_maxima} km/h")

print("\nIntentando establecer una velocidad inválida (demasiado alta)...")
coche_1.velocidad_maxima = 350 # Esto invoca al setter
print(f"Velocidad después de intento inválido: {coche_1.velocidad_maxima} km/h")

print("\nIntentando establecer una velocidad inválida (demasiado baja)...")
coche_1.velocidad_maxima = 40 # Esto invoca al setter
print(f"Velocidad después de intento inválido: {coche_1.velocidad_maxima} km/h")

print("\nEstableciendo una velocidad válida...")
coche_1.velocidad_maxima = 200 # Esto invoca al setter
print(f"Velocidad final del {coche_1.marca} {coche_1.modelo}: {coche_1.velocidad_maxima} km/h")

print("\n")

# =============================================================================
# SECCIÓN 4: ENCAPSULAMIENTO EN HERENCIA
# =============================================================================

print("=============================================================================")
print("SECCIÓN 4: ENCAPSULAMIENTO EN HERENCIA")
print("=============================================================================")

print("\nEl encapsulamiento también juega un papel importante en la herencia.")
print("Los atributos protegidos (_atributo) son accesibles en subclases, mientras")
print("que los privados (__atributo) siguen siendo "privados" para la clase base.")

# -----------------------------------------------------------------------------
# SECCIÓN 4.1: ATRIBUTOS PROTEGIDOS EN HERENCIA
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 4.1: ATRIBUTOS PROTEGIDOS EN HERENCIA")
print("-----------------------------------------------------------------------------")

class Animal:
    """
    Clase base Animal con un atributo protegido.
    """
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad # Atributo protegido
        print(f"  [INFO] Animal '{self.nombre}' creado con edad protegida: {self._edad} años.")

class Perro(Animal):
    """
    Subclase Perro que accede al atributo protegido de la clase base.
    """
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza
        print(f"  [INFO] Perro '{self.nombre}' de raza {self.raza} creado.")

    def mostrar_edad(self):
        """
        Método para mostrar la edad del perro, accediendo al atributo protegido.
        """
        print(f"  [DEBUG] Accediendo a la edad protegida de '{self.nombre}'.")
        print(f"El perro {self.nombre} tiene {self._edad} años.")

print("\nCreando instancias de Animal y Perro...")
animal_generico = Animal("León", 5)
perro_1 = Perro("Chester", 3, "Husky")

print("\n--- Acceso a atributo protegido desde la subclase ---")
perro_1.mostrar_edad()
print("   [NOTA] La subclase Perro puede acceder directamente a '_edad' de Animal.")

print("\n--- Acceso directo a atributo protegido desde fuera (posible pero no recomendado) ---")
print(f"Edad de {animal_generico.nombre} (acceso directo): {animal_generico._edad} años.")
print("   [NOTA] Aunque es posible, la convención sugiere evitar este acceso directo.")

print("\n")

# -----------------------------------------------------------------------------
# SECCIÓN 4.2: ATRIBUTOS PRIVADOS EN HERENCIA
# -----------------------------------------------------------------------------

print("\n-----------------------------------------------------------------------------")
print("SECCIÓN 4.2: ATRIBUTOS PRIVADOS EN HERENCIA")
print("-----------------------------------------------------------------------------")

class BaseConPrivado:
    """
    Clase base con un atributo privado.
    """
    def __init__(self, valor_secreto):
        self.__secreto = valor_secreto # Atributo privado
        print(f"  [INFO] BaseConPrivado creada. Secreto inicializado.")

    def obtener_secreto_base(self):
        """
        Método público para obtener el secreto desde la clase base.
        """
        print(f"  [DEBUG] Obteniendo secreto desde BaseConPrivado.")
        return self.__secreto

class Derivada(BaseConPrivado):
    """
    Subclase que intenta acceder al atributo privado de la clase base.
    """
    def __init__(self, valor_secreto, dato_extra):
        super().__init__(valor_secreto)
        self.dato_extra = dato_extra
        print(f"  [INFO] Derivada creada con dato extra: {self.dato_extra}.")

    def intentar_obtener_secreto(self):
        """
        Intenta acceder al atributo privado de la clase base.
        """
        print(f"  [DEBUG] Intentando obtener secreto desde Derivada...")
        try:
            # Esto fallará porque __secreto se ha convertido en _BaseConPrivado__secreto
            print(f"Secreto (intento directo): {self.__secreto}")
        except AttributeError as e:
            print(f"   [ERROR] Fallo al acceder a __secreto directamente en Derivada: {e}")
            print("   [NOTA] El atributo privado de la clase base no es directamente accesible")
            print("   en la subclase. El name mangling lo hace único para la clase base.")
            print("   Para acceder, se debería usar el método público de la clase base.")

print("\nCreando instancias de BaseConPrivado y Derivada...")
base_obj = BaseConPrivado("MiSecretoBase")
derivada_obj = Derivada("OtroSecreto", "Información Adicional")

print("\n--- Acceso al secreto desde la clase base ---")
print(f"Secreto de base_obj: {base_obj.obtener_secreto_base()}")

print("\n--- Intento de acceso al secreto desde la subclase ---")
derivada_obj.intentar_obtener_secreto()

print("\n")

# =============================================================================
# SECCIÓN 5: ENCAPSULAMIENTO Y COMPOSICIÓN (FUNCIONALIDAD EXTRA)
# =============================================================================

print("=============================================================================")
print("SECCIÓN 5: ENCAPSULAMIENTO Y COMPOSICIÓN (FUNCIONALIDAD EXTRA)")
print("=============================================================================")

print("\nLa composición es otra forma de construir clases complejas, donde una clase")
print("contiene instancias de otras clases. El encapsulamiento es clave aquí para")
print("mantener la independencia de los componentes.")

class Motor:
    """
    Clase Motor, un componente interno de un vehículo.
    """
    def __init__(self, tipo, potencia):
        self.tipo = tipo
        self.__potencia = potencia # Atributo privado
        self.__encendido = False
        print(f"  [INFO] Motor {self.tipo} de {self.__potencia} HP creado.")

    def _encender(self):
        """
        Método protegido para encender el motor.
        """
        if not self.__encendido:
            self.__encendido = True
            print(f"  [INFO] Motor {self.tipo} encendido.")
        else:
            print(f"  [INFO] Motor {self.tipo} ya está encendido.")

    def _apagar(self):
        """
        Método protegido para apagar el motor.
        """
        if self.__encendido:
            self.__encendido = False
            print(f"  [INFO] Motor {self.tipo} apagado.")
        else:
            print(f"  [INFO] Motor {self.tipo} ya está apagado.")

    def obtener_estado(self):
        """
        Método público para obtener el estado de encendido del motor.
        """
        return "encendido" if self.__encendido else "apagado"

class Vehiculo:
    """
    Clase Vehiculo que usa composición con la clase Motor.
    """
    def __init__(self, marca, modelo, tipo_motor, potencia_motor):
        self.marca = marca
        self.modelo = modelo
        # Composición: el Vehiculo "tiene un" Motor
        self.__motor = Motor(tipo_motor, potencia_motor) # El motor es un detalle interno
        print(f"  [INFO] Vehículo {self.marca} {self.modelo} creado con un motor {tipo_motor}.")

    def arrancar(self):
        """
        Arranca el vehículo, delegando la acción al motor.
        """
        print(f"\n[ACCIÓN] Intentando arrancar el {self.marca} {self.modelo}...")
        self.__motor._encender() # Acceso al método protegido del componente
        print(f"  [INFO] El vehículo {self.marca} {self.modelo} está {self.__motor.obtener_estado()}.")

    def detener(self):
        """
        Detiene el vehículo, delegando la acción al motor.
        """
        print(f"\n[ACCIÓN] Intentando detener el {self.marca} {self.modelo}...")
        self.__motor._apagar() # Acceso al método protegido del componente
        print(f"  [INFO] El vehículo {self.marca} {self.modelo} está {self.__motor.obtener_estado()}.")

    def obtener_info_motor(self):
        """
        Método público para obtener información del motor sin exponer el objeto Motor directamente.
        """
        print(f"\n[INFO] Obteniendo información del motor del {self.marca} {self.modelo}.")
        return f"Tipo: {self.__motor.tipo}, Estado: {self.__motor.obtener_estado()}"

print("\nCreando un Vehículo con un Motor...")
mi_coche = Vehiculo("Ford", "Fiesta", "Gasolina", 100)

print("\n--- Operaciones con el Vehículo ---")
mi_coche.arrancar()
mi_coche.arrancar() # Intentar arrancar de nuevo
mi_coche.detener()
mi_coche.detener() # Intentar detener de nuevo

print(mi_coche.obtener_info_motor())

print("\n--- Intento de acceso directo al motor (manejo de errores) ---")
print("Intentando acceder directamente al objeto motor del vehículo...")
try:
    print(mi_coche.__motor) # Esto fallará
except AttributeError as e:
    print(f"   [ERROR] Fallo al acceder directamente a __motor: {e}")
    print("   [NOTA] El objeto Motor está encapsulado dentro de Vehiculo, lo que")
    print("   protege su implementación interna y promueve una interfaz limpia.")

print("\n")

# =============================================================================
# SECCIÓN 6: RESUMEN Y MEJORES PRÁCTICAS
# =============================================================================

print("=============================================================================")
print("SECCIÓN 6: RESUMEN Y MEJORES PRÁCTICAS")
print("=============================================================================")

print("\nEl encapsulamiento en Python, aunque basado en convenciones, es crucial para:")
print("  - **Modularidad**: Las clases son unidades autocontenidas.")
print("  - **Mantenibilidad**: Los cambios internos no afectan el código externo.")
print("  - **Reusabilidad**: Componentes bien encapsulados son más fáciles de reutilizar.")
print("  - **Control de acceso**: Permite validar datos y mantener la integridad del objeto.")

print("\n**Mejores Prácticas:**")
print("  - Usa atributos públicos para datos que pueden ser accedidos y modificados libremente.")
print("  - Usa atributos protegidos (`_`) para indicar que un miembro es para uso interno")
print("    de la clase o sus subclases, pero no para el uso externo directo.")
print("  - Usa atributos privados (`__`) para ocultar detalles de implementación que no")
print("    deben ser tocados desde fuera de la clase, incluso por subclases.")
print("  - Prefiere `@property` para crear interfaces controladas para atributos, en lugar")
print("    de getters y setters manuales, para un código más "Pythonico" y legible.")
print("  - La composición es una herramienta poderosa para construir objetos complejos")
print("    manteniendo el encapsulamiento de sus partes.")

print("\n¡Fin de la guía de encapsulamiento en Python!")
print("=============================================================================")

