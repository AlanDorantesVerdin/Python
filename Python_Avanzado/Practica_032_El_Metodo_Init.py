
"""
Tema: El método __init__ de Python para principiantes
Autor: Alan
Fecha: 2025-09-18
"""

# =============================================================================
# 1. INTRODUCCIÓN A LAS CLASES Y OBJETOS SIN __init__
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 1: INTRODUCCIÓN A LAS CLASES Y OBJETOS SIN __init__")
print("="*80 + "\n")

# Explicación: Una clase es un "plano" para crear objetos. Define atributos (datos) y métodos (funciones)
# que los objetos de esa clase tendrán. Aquí, definimos una clase `Usuario`.
class UsuarioSinInit:
    # Atributos de clase: Estos atributos son compartidos por todas las instancias de la clase
    # y se inicializan con valores por defecto. No son específicos de cada usuario.
    nombre = "Sin nombre"
    apellidos = "Sin apellidos"
    edad = 0
    direccion = "Sin dirección"
    telefono = "Sin teléfono"

    # Métodos: Son funciones que pertenecen a la clase y operan sobre los objetos.
    # `self` se refiere a la instancia del objeto que llama al método.
    def iniciar_sesion(self):
        print(f"El usuario {self.nombre} ha iniciado sesión.")

    def cerrar_sesion(self):
        print(f"El usuario {self.nombre} ha cerrado sesión.")

    def cambiar_nombre_perfil(self):
        print(f"Se cambió el nombre del perfil de {self.nombre}.")

print("Creando una instancia de UsuarioSinInit...")
# Instanciación: Creamos un objeto (instancia) de la clase `UsuarioSinInit`.
usuario_1_sin_init = UsuarioSinInit()
print(f"Objeto creado: {usuario_1_sin_init}\n")

print("Inicializando datos del usuario_1_sin_init manualmente...")
# Inicialización de datos manual: Asignamos valores a los atributos del objeto directamente.
# Este método es propenso a errores y repetitivo para muchos objetos.
usuario_1_sin_init.nombre = "Enrique"
usuario_1_sin_init.apellidos = "Barros Fernández"
usuario_1_sin_init.edad = 32
usuario_1_sin_init.direccion = "C/Programación Fácil n.º 34"
usuario_1_sin_init.telefono = "123456789"

print("Datos del usuario_1_sin_init después de la inicialización manual:")
print(f"Nombre: {usuario_1_sin_init.nombre}")
print(f"Apellidos: {usuario_1_sin_init.apellidos}")
print(f"Edad: {usuario_1_sin_init.edad}")
print(f"Dirección: {usuario_1_sin_init.direccion}")
print(f"Teléfono: {usuario_1_sin_init.telefono}\n")

print("Llamando a un método del usuario_1_sin_init:")
usuario_1_sin_init.iniciar_sesion()
print("\n")

# =============================================================================
# 2. INTRODUCCIÓN AL MÉTODO ESPECIAL __init__
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 2: INTRODUCCIÓN AL MÉTODO ESPECIAL __init__")
print("="*80 + "\n")

# Explicación: El método `__init__` es un constructor. Se llama automáticamente
# cada vez que se crea una nueva instancia de la clase. Permite inicializar
# los atributos de la instancia con valores pasados como argumentos.
class UsuarioConInit:
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        # `self` se refiere a la instancia del objeto que se está creando.
        # Asignamos los argumentos pasados a los atributos de la instancia.
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono
        print(f"¡Hola! Se ha creado un nuevo usuario: {self.nombre}.")

    # Métodos (igual que antes, pero ahora los atributos están inicializados por __init__)
    def iniciar_sesion(self):
        print(f"El usuario {self.nombre} ha iniciado sesión.")

    def cerrar_sesion(self):
        print(f"El usuario {self.nombre} ha cerrado sesión.")

    def cambiar_nombre_perfil(self):
        print(f"Se cambió el nombre del perfil de {self.nombre}.")

print("Creando una instancia de UsuarioConInit usando __init__...")
# Instanciación con __init__: Pasamos los valores directamente al crear el objeto.
usuario_2_con_init = UsuarioConInit("Ana",
                                    "García Pérez",
                                    25,
                                    "Av. Principal 10",
                                    "987654321")

print("Datos del usuario_2_con_init después de la inicialización con __init__:")
print(f"Nombre: {usuario_2_con_init.nombre}")
print(f"Apellidos: {usuario_2_con_init.apellidos}")
print(f"Edad: {usuario_2_con_init.edad}")
print(f"Dirección: {usuario_2_con_init.direccion}")
print(f"Teléfono: {usuario_2_con_init.telefono}\n")

print("Llamando a un método del usuario_2_con_init:")
usuario_2_con_init.iniciar_sesion()
print("\n")

# =============================================================================
# 3. USO DE ARGUMENTOS NOMBRADOS EN __init__
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 3: USO DE ARGUMENTOS NOMBRADOS EN __init__")
print("="*80 + "\n")

# Explicación: Podemos pasar argumentos a `__init__` usando sus nombres,
# lo que mejora la legibilidad y permite cambiar el orden de los argumentos.
print("Creando una instancia de UsuarioConInit usando argumentos nombrados...")
usuario_3_nombrado = UsuarioConInit(apellidos = "Martínez López",
                                    edad = 40,
                                    direccion = "Calle Falsa 123",
                                    telefono = "555123456",
                                    nombre = "Carlos")

print("Datos del usuario_3_nombrado:")
print(f"Nombre: {usuario_3_nombrado.nombre}")
print(f"Apellidos: {usuario_3_nombrado.apellidos}")
print(f"Edad: {usuario_3_nombrado.edad}")
print(f"Dirección: {usuario_3_nombrado.direccion}")
print(f"Teléfono: {usuario_3_nombrado.telefono}\n")

# =============================================================================
# 4. ATRIBUTOS DE CLASE VS. ATRIBUTOS DE INSTANCIA CON __init__
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 4: ATRIBUTOS DE CLASE VS. ATRIBUTOS DE INSTANCIA CON __init__")
print("="*80 + "\n")

# Explicación: Los atributos de clase son compartidos por todas las instancias.
# Los atributos de instancia son únicos para cada objeto y se definen típicamente en `__init__`.
class UsuarioMixto:
    # Atributo de clase: Compartido por todas las instancias de UsuarioMixto.
    # Por ejemplo, un contador de usuarios o una marca de tiempo global.
    hora_ultimo_inicio_global = None
    contador_usuarios = 0

    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        # Atributos de instancia: Únicos para cada objeto UsuarioMixto.
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono
        UsuarioMixto.contador_usuarios += 1 # Incrementamos el contador de usuarios al crear uno nuevo
        print(f"Usuario '{self.nombre}' creado. Total de usuarios: {UsuarioMixto.contador_usuarios}")

    def actualizar_hora_inicio(self, hora):
        # Actualiza la hora de inicio para esta instancia y también la global (para demostrar)
        self.hora_ultimo_inicio = hora # Atributo de instancia
        UsuarioMixto.hora_ultimo_inicio_global = hora # Atributo de clase
        print(f"[{self.nombre}] Hora de último inicio actualizada a: {hora}")

print("Creando usuario_4_mixto...")
usuario_4_mixto = UsuarioMixto("Laura", "Fernández Ruiz", 28, "Pza. Mayor 5", "600112233")

print("Creando usuario_5_mixto...")
usuario_5_mixto = UsuarioMixto("Pedro", "Gómez Sanz", 35, "Ronda de Toledo 8", "699887766")

print("\nEstado inicial de atributos:")
print(f"Usuario 4 Nombre: {usuario_4_mixto.nombre}")
print(f"Usuario 4 Hora último inicio (instancia): {getattr(usuario_4_mixto, 'hora_ultimo_inicio', 'No definido')}")
print(f"Usuario 5 Nombre: {usuario_5_mixto.nombre}")
print(f"Usuario 5 Hora último inicio (instancia): {getattr(usuario_5_mixto, 'hora_ultimo_inicio', 'No definido')}")
print(f"Hora último inicio (clase global): {UsuarioMixto.hora_ultimo_inicio_global}\n")

print("Actualizando hora de inicio para usuario_4_mixto...")
usuario_4_mixto.actualizar_hora_inicio("2025-09-18 10:00")

print("\nEstado de atributos después de la actualización:")
print(f"Usuario 4 Nombre: {usuario_4_mixto.nombre}")
print(f"Usuario 4 Hora último inicio (instancia): {usuario_4_mixto.hora_ultimo_inicio}")
print(f"Usuario 5 Nombre: {usuario_5_mixto.nombre}")
print(f"Usuario 5 Hora último inicio (instancia): {getattr(usuario_5_mixto, 'hora_ultimo_inicio', 'No definido')}")
print(f"Hora último inicio (clase global): {UsuarioMixto.hora_ultimo_inicio_global}\n")

# =============================================================================
# 5. VALORES POR DEFECTO EN __init__ Y MANEJO DE ERRORES BÁSICO
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 5: VALORES POR DEFECTO EN __init__ Y MANEJO DE ERRORES BÁSICO")
print("="*80 + "\n")

# Explicación: Podemos asignar valores por defecto a los parámetros de `__init__`.
# Esto hace que algunos argumentos sean opcionales al crear una instancia.
# También, implementamos un manejo de errores básico para la edad.
class UsuarioFlexible:
    def __init__(self, nombre, apellidos, edad=18, direccion="Desconocida", telefono="N/A"):
        # Manejo de errores educativo: Validamos la edad. Si es inválida, asignamos un valor por defecto
        # y mostramos un mensaje, en lugar de detener el programa abruptamente.
        if not isinstance(edad, int) or edad < 0:
            print(f"[ADVERTENCIA] Edad inválida '{edad}' para {nombre}. Se asignará 18 por defecto.")
            self.edad = 18
        else:
            self.edad = edad

        self.nombre = nombre
        self.apellidos = apellidos
        self.direccion = direccion
        self.telefono = telefono
        print(f"Usuario flexible '{self.nombre}' creado con edad {self.edad}.")

    def mostrar_info(self):
        print(f"  Nombre: {self.nombre} {self.apellidos}")
        print(f"  Edad: {self.edad}")
        print(f"  Dirección: {self.direccion}")
        print(f"  Teléfono: {self.telefono}\n")

print("Creando usuario_6_flexible (con valores por defecto)...")
usuario_6_flexible = UsuarioFlexible("Marta", "Ruiz")
print("Información de usuario_6_flexible:")
usuario_6_flexible.mostrar_info()

print("Creando usuario_7_flexible (con todos los valores)...")
usuario_7_flexible = UsuarioFlexible("David", "Sánchez", 29, "Calle Sol 7", "678901234")
print("Información de usuario_7_flexible:")
usuario_7_flexible.mostrar_info()

print("Creando usuario_8_flexible (con edad inválida para demostrar manejo de errores)...")
usuario_8_flexible = UsuarioFlexible("Elena", "Blanco", edad=-5)
print("Información de usuario_8_flexible:")
usuario_8_flexible.mostrar_info()

print("Creando usuario_9_flexible (con edad no numérica)...")
usuario_9_flexible = UsuarioFlexible("Fran", "Vázquez", edad="veinte")
print("Información de usuario_9_flexible:")
usuario_9_flexible.mostrar_info()

# =============================================================================
# 6. FUNCIONALIDAD EXTRA: MÉTODO __str__ PARA REPRESENTACIÓN DE OBJETOS
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 6: FUNCIONALIDAD EXTRA: MÉTODO __str__")
print("="*80 + "\n")

# Explicación: El método especial `__str__` permite definir cómo se representa
# un objeto como una cadena de texto, lo cual es útil para depuración y visualización.
class UsuarioConStr:
    def __init__(self, nombre, apellidos, edad):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    def __str__(self):
        # Retorna una cadena descriptiva del objeto.
        return f"Usuario: {self.nombre} {self.apellidos}, Edad: {self.edad}"

    def __repr__(self):
        # __repr__ es para la representación "oficial" del objeto, útil para desarrolladores.
        return f"UsuarioConStr(nombre='{self.nombre}', apellidos='{self.apellidos}', edad={self.edad})"

print("Creando una instancia de UsuarioConStr...")
usuario_10_str = UsuarioConStr("Gema", "Herrera", 22)

print("Imprimiendo el objeto directamente (usa __str__):")
print(usuario_10_str)

print("Usando repr() para ver la representación oficial (usa __repr__):")
print(repr(usuario_10_str))

print("\n")

# =============================================================================
# 7. PROGRESIÓN AVANZADA: HERENCIA Y __init__
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 7: PROGRESIÓN AVANZADA: HERENCIA Y __init__")
print("="*80 + "\n")

# Explicación: La herencia permite que una clase (clase hija) herede atributos
# y métodos de otra clase (clase padre). `__init__` juega un papel crucial aquí.
class Admin(UsuarioConStr):
    def __init__(self, nombre, apellidos, edad, nivel_acceso):
        # Llamamos al __init__ de la clase padre (UsuarioConStr) para inicializar
        # los atributos heredados (nombre, apellidos, edad).
        super().__init__(nombre, apellidos, edad)
        self.nivel_acceso = nivel_acceso # Atributo específico de la clase Admin
        print(f"Administrador '{self.nombre}' creado con nivel de acceso: {self.nivel_acceso}.")

    def __str__(self):
        # Sobreescribimos __str__ para incluir el nivel de acceso.
        return f"ADMIN: {self.nombre} {self.apellidos}, Edad: {self.edad}, Nivel: {self.nivel_acceso}"

    def gestionar_usuarios(self):
        print(f"Admin {self.nombre} está gestionando usuarios.")

print("Creando una instancia de Admin (hereda de UsuarioConStr)...")
admin_1 = Admin("Javier", "Ruiz", 45, "SuperAdmin")

print("Información del administrador:")
print(admin_1)
admin_1.gestionar_usuarios()
print("\n")

# =============================================================================
# 8. MANEJO DE ERRORES AVANZADO: Excepciones personalizadas
# =============================================================================
print("\n" + "="*80)
print("SECCIÓN 8: MANEJO DE ERRORES AVANZADO: Excepciones personalizadas")
print("="*80 + "\n")

# Explicación: En lugar de solo imprimir advertencias, podemos definir nuestras
# propias excepciones para manejar situaciones específicas de error de manera más robusta.
class ErrorEdadInvalida(ValueError):
    """Excepción personalizada para cuando la edad es inválida."""
    pass

class UsuarioEstricto:
    def __init__(self, nombre, edad):
        if not isinstance(edad, int) or not (0 < edad < 120):
            # Lanzamos nuestra excepción personalizada si la edad no es válida.
            raise ErrorEdadInvalida(f"La edad '{edad}' no es un valor válido. Debe ser un entero entre 1 y 119.")
        self.nombre = nombre
        self.edad = edad
        print(f"Usuario estricto '{self.nombre}' creado con edad {self.edad}.")

print("Intentando crear usuarios con UsuarioEstricto...")

try:
    usuario_valido = UsuarioEstricto("Luis", 30)
    print(f"Usuario válido creado: {usuario_valido.nombre}\n")
except ErrorEdadInvalida as e:
    print(f"[ERROR] No se pudo crear el usuario: {e}\n")

try:
    usuario_edad_negativa = UsuarioEstricto("Nuria", -10)
except ErrorEdadInvalida as e:
    print(f"[ERROR] No se pudo crear el usuario: {e}\n")

try:
    usuario_edad_texto = UsuarioEstricto("Pablo", "treinta")
except ErrorEdadInvalida as e:
    print(f"[ERROR] No se pudo crear el usuario: {e}\n")

print("\n" + "="*80)
print("FIN DEL SCRIPT")
print("="*80 + "\n")

