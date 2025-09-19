'''
Tema: Programación Defensiva Paso a Paso: Guía Definitiva con Python
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script explora los fundamentos y técnicas avanzadas de la programación defensiva en Python.
Se cubren diferentes tipos de errores, métodos para su manejo (try-except-finally), validación de entradas,
aserciones (assert) y la creación de excepciones personalizadas, todo con un enfoque educativo y práctico.
'''

print("======================================================================")
print("               PROGRAMACIÓN DEFENSIVA EN PYTHON                       ")
print("======================================================================")
print("\nEste script te guiará a través de los conceptos clave de la programación defensiva en Python,")
print("mostrando cómo anticipar y manejar errores para crear aplicaciones más robustas y confiables.")
print("¡Prepárate para aprender a escribir código a prueba de balas!")

# ======================================================================
# 1. INTRODUCCIÓN A LOS ERRORES EN PYTHON
# ======================================================================
print("\n" + "="*70)
print("1. INTRODUCCIÓN A LOS ERRORES EN PYTHON")
print("="*70)
print("\nEn Python, los errores se clasifican principalmente en dos tipos:")
print("  - Errores de Sintaxis (SyntaxError): Problemas en la estructura del código que impiden su ejecución.")
print("  - Excepciones (Exceptions): Errores detectados durante la ejecución del programa.")

print("\n--- 1.1. EJEMPLO DE SYNTAXERROR ---")
print("Un SyntaxError ocurre cuando el intérprete de Python no puede entender el código debido a una estructura incorrecta.")
print("Por ejemplo, un ")
# El siguiente bloque de código generaría un SyntaxError si se descomentara.
# if (a > b) {
#
# }
# print("  -> Intenta descomentar las líneas anteriores y ejecutar para ver el error.")

print("\n--- 1.2. EJEMPLO DE NAMEERROR ---")
print("Un NameError ocurre cuando intentamos usar una variable o función que no ha sido definida.")
# El siguiente bloque de código generaría un NameError si se descomentara.
# print(variable_no_definida)
# print("  -> Intenta descomentar la línea anterior y ejecutar para ver el error.")

print("\n--- 1.3. BUCLES INFINITOS (NO ES UN ERROR, PERO ES UN PROBLEMA COMÚN) ---")
print("Aunque no es un error en sí, un bucle infinito puede congelar tu programa. Es crucial entender cómo evitarlos.")
print("Ejemplo de bucle infinito (NO EJECUTAR, solo para demostración):")
print("  numero = 0")
print("  while numero < 4:")
print("      print(numero)")
print("  -> Este bucle nunca termina porque 

numero` nunca se incrementa y siempre es menor que 4.")

print("\n--- 1.4. CÓMO EVITAR UN BUCLE INFINITO ---")
print("La solución es asegurarse de que la condición del bucle eventualmente se vuelva falsa.")
print("Ejemplo corregido:")
numero = 0
while numero < 4:
    numero += 1 # Incrementamos la variable para que el bucle termine
    print(f"  Número actual: {numero}")
print("  -> El bucle ha terminado correctamente.")

print("\n--- 1.5. EJEMPLO DE TYPEERROR ---")
print("Un TypeError ocurre cuando una operación se aplica a un objeto de tipo inapropiado.")
print("Por ejemplo, intentar concatenar un string con un entero sin conversión explícita.")
def sumar(a, b):
    return a + b

print("  -> Intentando sumar dos strings: ", sumar("¡hola ", "mundo!"))
print("  -> Intentando sumar dos números: ", sumar(10, 70))

# El siguiente bloque de código generaría un TypeError si se descomentara.
# print("  -> Intentando sumar un string y un número (esto causará un TypeError):")
# print(sumar("¡hola", 10))
# print("  -> Intenta descomentar las líneas anteriores y ejecutar para ver el error.")

# ======================================================================
# 2. MANEJO DE EXCEPCIONES CON TRY-EXCEPT-FINALLY
# ======================================================================
print("\n" + "="*70)
print("2. MANEJO DE EXCEPCIONES CON TRY-EXCEPT-FINALLY")
print("="*70)
print("\nLa estructura `try-except-finally` es la forma estándar de manejar errores en Python.")
print("Permite que tu programa continúe ejecutándose incluso si ocurre un error.")

print("\n--- 2.1. ESTRUCTURA BÁSICA ---")
print("  `try`: Bloque de código donde se espera que ocurra una excepción.")
print("  `except`: Bloque de código que se ejecuta si ocurre una excepción en el `try`.")
print("  `finally`: Bloque de código que siempre se ejecuta, ocurra o no una excepción.")

print("\n--- 2.2. EJEMPLO DE ZERODIVISIONERROR ---")
print("Este error ocurre cuando intentamos dividir un número por cero.")

def dividir_seguro(dividendo, divisor):
    try:
        print(f"  Intentando dividir {dividendo} entre {divisor}...")
        resultado = round(dividendo / divisor, 2)
        print(f"  El resultado de la división es: {resultado}")
    except ZeroDivisionError:
        print("  ¡Error! No se puede dividir por cero. Por favor, introduce un divisor diferente de cero.")
    except TypeError:
        print("  ¡Error! Los valores deben ser numéricos. Asegúrate de introducir números válidos.")
    except Exception as e:
        print(f"  Ocurrió un error inesperado: {e}")
    finally:
        print("  -> La operación de división ha finalizado (siempre se ejecuta).")
    print("-"*30)

print("\n--- Caso 1: División exitosa ---")
dividir_seguro(10, 3)

print("\n--- Caso 2: División por cero ---")
dividir_seguro(10, 0)

print("\n--- Caso 3: Tipo de dato incorrecto ---")
dividir_seguro(10, "texto")

print("\n--- 2.3. MÚLTIPLES EXCEPT ---")
print("Podemos especificar múltiples bloques `except` para manejar diferentes tipos de excepciones de manera específica.")
print("Esto permite un manejo de errores más granular y mensajes más útiles para el usuario.")

# El ejemplo `dividir_seguro` ya demuestra esto.

print("\n--- 2.4. EXCEPT GENÉRICO ---")
print("Un `except` sin especificar el tipo de excepción capturará cualquier error. Es útil como último recurso, pero menos específico.")
print("Ejemplo (menos recomendado para errores específicos):")

def dividir_generico(dividendo, divisor):
    try:
        print(f"  Intentando dividir {dividendo} entre {divisor}...")
        resultado = round(dividendo / divisor, 2)
        print(f"  El resultado de la división es: {resultado}")
    except:
        print("  ¡Ocurrió un error inesperado durante la división!")
    finally:
        print("  -> La operación de división ha finalizado.")
    print("-"*30)

dividir_generico(10, "cadena")
dividir_generico(10, 0)

# ======================================================================
# 3. VALIDACIÓN DE ENTRADAS DEL USUARIO
# ======================================================================
print("\n" + "="*70)
print("3. VALIDACIÓN DE ENTRADAS DEL USUARIO")
print("="*70)
print("\nUna parte fundamental de la programación defensiva es validar las entradas del usuario.")
print("Esto evita que datos incorrectos o maliciosos causen errores en nuestro programa.")

print("\n--- 3.1. VALIDACIÓN BÁSICA CON BUCLES Y TRY-EXCEPT ---")
print("Usaremos un bucle `while` junto con `try-except` para pedir al usuario que reintroduzca un valor hasta que sea válido.")

while True:
    try:
        edad = int(input("  Introduce tu edad (número entero): "))
        if edad < 0 or edad > 120:
            print("  Edad inválida. Por favor, introduce una edad entre 0 y 120.")
            continue # Vuelve a pedir la edad
        break # Si la edad es válida, salimos del bucle
    except ValueError:
        print("  ¡Entrada inválida! Por favor, introduce un número entero para la edad.")

print(f"  -> Tu edad es: {edad} años. ¡Gracias por la información!")
print("-"*30)

print("\n--- 3.2. VALIDACIÓN DE CADENAS CON .isdigit() ---")
print("El método `.isdigit()` es útil para verificar si una cadena contiene solo dígitos.")
print("  Ejemplo: '10'.isdigit() -> ", "10".isdigit())
print("  Ejemplo: '10.5656'.isdigit() -> ", "10.5656".isdigit())
print("  Ejemplo: 'abcde'.isdigit() -> ", "abcde".isdigit())

print("\n  Uso práctico para validar una edad (solo dígitos enteros):")
bandera_edad_valida = False
while not bandera_edad_valida:
    edad_str = input("  Introduzca su edad (solo números enteros): ")
    if edad_str.isdigit():
        edad_num = int(edad_str)
        if 0 <= edad_num <= 120:
            print(f"  -> Usted tiene {edad_num} años. ¡Validación exitosa!")
            bandera_edad_valida = True
        else:
            print("  Edad fuera de rango. Por favor, introduce una edad entre 0 y 120.")
    else:
        print("  ¡Entrada inválida! Por favor, introduzca solo números enteros.")
print("-"*30)

print("\n--- 3.3. VALIDACIÓN DE TIPOS CON isinstance() ---")
print("La función `isinstance()` es la forma recomendada de verificar el tipo de un objeto en Python.")
print("Es más flexible que `type() ==` porque considera la herencia.")

valor_str = "Python: El poder de los objetos"
valor_int = 10
valor_float = 3.14

print(f"  Verificando '{valor_str}':")
if isinstance(valor_str, str):
    print("    -> Es una cadena (str).")
else:
    print(f"    -> No es una cadena, es {type(valor_str).__name__}.")

print(f"  Verificando '{valor_int}':")
if isinstance(valor_int, str):
    print("    -> Es una cadena (str).")
else:
    print(f"    -> No es una cadena, es {type(valor_int).__name__}.")

print(f"  Verificando '{valor_float}':")
if isinstance(valor_float, (int, float)):
    print("    -> Es un número (int o float).")
else:
    print(f"    -> No es un número, es {type(valor_float).__name__}.")
print("-"*30)

print("\n--- 3.4. VALIDACIÓN DE LONGITUD Y FORMATO (CONTRASEÑAS) ---")
print("Un ejemplo común es validar la longitud de una contraseña.")

bandera_contrasena_valida = False
while not bandera_contrasena_valida:
    contrasena = input("  Introduzca la contraseña (mínimo 8 caracteres): ")
    if len(contrasena) >= 8:
        print("  -> Contraseña establecida correctamente. ¡Segura!")
        bandera_contrasena_valida = True
    else:
        print("  ¡Advertencia! La contraseña debe tener al menos 8 caracteres. Inténtalo de nuevo.")
print("-"*30)

print("\n--- 3.5. VALIDACIÓN DE RANGO NUMÉRICO ---")
print("Asegurarse de que un número esté dentro de un rango específico.")

bandera_numero_valido = False
while not bandera_numero_valido:
    try:
        numero_usuario = int(input("  Escribe un número del 1 al 10: "))
        if 1 <= numero_usuario <= 10:
            print(f"  -> ¡Excelente! El número introducido es: {numero_usuario}.")
            bandera_numero_valido = True
        else:
            print("  ¡Ups! Dije un número del 1 al 10. Inténtalo de nuevo.")
    except ValueError:
        print("  ¡Eso no es un valor válido! Por favor, introduce un número entero.")
print("-"*30)

# ======================================================================
# 4. ASERCIONES (ASSERT) PARA VERIFICAR CONDICIONES INTERNAS
# ======================================================================
print("\n" + "="*70)
print("4. ASERCIONES (ASSERT) PARA VERIFICAR CONDICIONES INTERNAS")
print("="*70)
print("\nLas aserciones son declaraciones que verifican si una condición es verdadera.")
print("Si la condición es falsa, Python lanza un `AssertionError`.")
print("Son útiles para detectar errores de programación y condiciones inesperadas durante el desarrollo.")
print("¡Importante! Las aserciones pueden ser deshabilitadas en producción con `python -O`.")

print("\n--- 4.1. SINTAXIS BÁSICA ---")
print("  `assert condicion, 'Mensaje de error'`")

print("\n--- 4.2. EJEMPLO DE ASERCIÓN SIMPLE ---")
print("  Verificando que una variable tenga un valor esperado.")
a = 0
print(f"  Valor de 'a' antes de la aserción: {a}")
try:
    assert a == 0, "El valor de 'a' debería ser 0"
    print("  -> Aserción exitosa: 'a' es 0.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")

a = 1
print(f"\n  Valor de 'a' antes de la aserción: {a}")
try:
    assert a == 0, "El valor de 'a' debería ser 0"
    print("  -> Aserción exitosa: 'a' es 0.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")
print("-"*30)

print("\n--- 4.3. ASERCIONES PARA COMPROBAR LA PRESENCIA EN UNA LISTA ---")
numeros = [6, 5, 4, 2, 1]
print(f"  Lista de números: {numeros}")
try:
    assert 7 not in numeros, "El número 7 no debería estar en la lista."
    print("  -> Aserción exitosa: 7 no está en la lista.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")

try:
    assert 5 in numeros, "El número 5 debería estar en la lista."
    print("  -> Aserción exitosa: 5 está en la lista.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")
print("-"*30)

print("\n--- 4.4. ASERCIONES PARA VALIDAR TIPOS DE DATOS ---")
print("  Podemos usar `isinstance` con `assert` para verificar tipos.")

lista_ejemplo = [1, 2, 3]
print(f"  Objeto a verificar: {lista_ejemplo} (tipo: {type(lista_ejemplo).__name__})")
try:
    assert isinstance(lista_ejemplo, list), "El objeto debería ser una lista."
    print("  -> Aserción exitosa: El objeto es una lista.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")

try:
    assert isinstance(lista_ejemplo, tuple), "El objeto debería ser una tupla."
    print("  -> Aserción exitosa: El objeto es una tupla.")
except AssertionError as e:
    print(f"  ¡Error de aserción! {e}")
print("-"*30)

print("\n--- 4.5. ASERCIONES EN FUNCIONES (CÁLCULO DE IMC) ---")
print("Las aserciones son excelentes para validar precondiciones en funciones.")

def calcular_imc(peso, altura):
    """
    Calcula el Índice de Masa Corporal (IMC).
    Requiere: peso (kg) y altura (m) deben ser números positivos.
    """
    assert isinstance(peso, (int, float)) and peso > 0, "El peso debe ser un número positivo."
    assert isinstance(altura, (int, float)) and altura > 0, "La altura debe ser un número positivo."
    
    imc = peso / (altura ** 2)
    return imc

print("  Ejemplo de uso correcto:")
try:
    imc_calculado = calcular_imc(70, 1.75)
    print(f"    IMC para 70kg y 1.75m: {round(imc_calculado, 2)}")
except AssertionError as e:
    print(f"    ¡Error de aserción en IMC! {e}")

print("\n  Ejemplo con peso inválido (cero):")
try:
    imc_calculado = calcular_imc(0, 1.70)
    print(f"    IMC para 0kg y 1.70m: {round(imc_calculado, 2)}")
except AssertionError as e:
    print(f"    ¡Error de aserción en IMC! {e}")

print("\n  Ejemplo con altura inválida (negativa):")
try:
    imc_calculado = calcular_imc(65, -1.60)
    print(f"    IMC para 65kg y -1.60m: {round(imc_calculado, 2)}")
except AssertionError as e:
    print(f"    ¡Error de aserción en IMC! {e}")
print("-"*30)

# ======================================================================
# 5. LANZAMIENTO DE EXCEPCIONES PERSONALIZADAS (RAISE)
# ======================================================================
print("\n" + "="*70)
print("5. LANZAMIENTO DE EXCEPCIONES PERSONALIZADAS (RAISE)")
print("="*70)
print("\nAdemás de manejar excepciones, a veces necesitamos *lanzar* nuestras propias excepciones.")
print("Esto es útil cuando una condición de error específica de nuestra lógica de negocio se cumple.")
print("La palabra clave `raise` se usa para esto.")

print("\n--- 5.1. EJEMPLO BÁSICO DE RAISE ---")
print("  Lanzar un `TypeError` si un valor no es del tipo esperado.")

def procesar_entero(valor):
    if not isinstance(valor, int):
        raise TypeError("El valor proporcionado debe ser un número entero.")
    print(f"  -> Valor entero procesado exitosamente: {valor}")

try:
    procesar_entero(100)
    procesar_entero(3.14)
except TypeError as e:
    print(f"  ¡Error al procesar! {e}")
print("-"*30)

print("\n--- 5.2. CREANDO EXCEPCIONES PERSONALIZADAS ---")
print("Podemos definir nuestras propias clases de excepción heredando de `Exception`.")
print("Esto mejora la legibilidad y permite un manejo de errores más semántico.")

class ExcepcionRangoInvalido(Exception):
    """Excepción personalizada para valores fuera de un rango permitido."""
    def __init__(self, valor, minimo, maximo, mensaje="Valor fuera de rango."):
        self.valor = valor
        self.minimo = minimo
        self.maximo = maximo
        super().__init__(f"{mensaje} (Valor: {valor}, Rango permitido: {minimo}-{maximo})")

def obtener_calificacion(calificacion):
    if not isinstance(calificacion, (int, float)):
        raise TypeError("La calificación debe ser un número.")
    if not (0 <= calificacion <= 100):
        raise ExcepcionRangoInvalido(calificacion, 0, 100, "La calificación debe estar entre 0 y 100.")
    print(f"  -> Calificación '{calificacion}' registrada correctamente.")

print("\n  Ejemplo de uso de excepción personalizada:")
try:
    obtener_calificacion(85)
    obtener_calificacion(105) # Esto lanzará la excepción personalizada
except ExcepcionRangoInvalido as e:
    print(f"  ¡Error de calificación! {e}")
except TypeError as e:
    print(f"  ¡Error de tipo! {e}")

print("\n  Ejemplo con tipo incorrecto:")
try:
    obtener_calificacion("noventa")
except ExcepcionRangoInvalido as e:
    print(f"  ¡Error de calificación! {e}")
except TypeError as e:
    print(f"  ¡Error de tipo! {e}")
print("-"*30)

# ======================================================================
# 6. FUNCIONALIDADES EXTRA: DECORADORES PARA VALIDACIÓN
# ======================================================================
print("\n" + "="*70)
print("6. FUNCIONALIDADES EXTRA: DECORADORES PARA VALIDACIÓN")
print("="*70)
print("\nLos decoradores son una forma elegante de añadir funcionalidad a funciones existentes.")
print("Podemos usarlos para implementar validaciones de entrada de manera reutilizable.")

def validar_argumentos(tipo_esperado):
    def decorador(func):
        def envoltura(*args, **kwargs):
            for arg in args:
                if not isinstance(arg, tipo_esperado):
                    raise TypeError(f"Argumento '{arg}' no es del tipo esperado: {tipo_esperado.__name__}")
            return func(*args, **kwargs)
        return envoltura
    return decorador

@validar_argumentos(int)
def multiplicar(a, b):
    """Multiplica dos números enteros."""
    return a * b

print("\n  Ejemplo de función con decorador de validación de tipo (int):")
try:
    print(f"    5 * 10 = {multiplicar(5, 10)}")
    print(f"    5 * 'a' = {multiplicar(5, 'a')}") # Esto lanzará un TypeError
except TypeError as e:
    print(f"    ¡Error de validación! {e}")
print("-"*30)

# ======================================================================
# 7. PROGRESIÓN LÓGICA: APLICACIÓN EN UN ESCENARIO REAL
# ======================================================================
print("\n" + "="*70)
print("7. PROGRESIÓN LÓGICA: APLICACIÓN EN UN ESCENARIO REAL")
print("="*70)
print("\nVamos a combinar varias técnicas de programación defensiva en un pequeño programa de gestión de inventario.")

class Producto:
    def __init__(self, nombre, precio, cantidad):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser un número positivo.")
        if not isinstance(cantidad, int) or cantidad < 0:
            raise ValueError("La cantidad debe ser un número entero no negativo.")
        
        self.nombre = nombre.strip()
        self.precio = precio
        self.cantidad = cantidad

    def __str__(self):
        return f"Producto: {self.nombre}, Precio: ${self.precio:.2f}, Cantidad: {self.cantidad}"

    def actualizar_cantidad(self, nueva_cantidad):
        if not isinstance(nueva_cantidad, int) or nueva_cantidad < 0:
            raise ValueError("La nueva cantidad debe ser un número entero no negativo.")
        self.cantidad = nueva_cantidad
        print(f"  -> Cantidad de '{self.nombre}' actualizada a {self.cantidad}.")

    def vender(self, cantidad_venta):
        if not isinstance(cantidad_venta, int) or cantidad_venta <= 0:
            raise ValueError("La cantidad a vender debe ser un número entero positivo.")
        if cantidad_venta > self.cantidad:
            raise ValueError(f"No hay suficiente stock de '{self.nombre}'. Disponible: {self.cantidad}, Solicitado: {cantidad_venta}")
        self.cantidad -= cantidad_venta
        print(f"  -> Se vendieron {cantidad_venta} unidades de '{self.nombre}'. Stock restante: {self.cantidad}.")

print("\n--- 7.1. CREACIÓN DE PRODUCTOS CON VALIDACIÓN ---")
try:
    print("  Intentando crear productos...")
    producto1 = Producto("Laptop", 1200.50, 10)
    print(f"    Creado: {producto1}")

    producto2 = Producto("Teclado", 75, 25)
    print(f"    Creado: {producto2}")

    # Intentando crear un producto con nombre vacío
    # producto_invalido_nombre = Producto("", 50, 5)

    # Intentando crear un producto con precio negativo
    # producto_invalido_precio = Producto("Ratón", -20, 15)

    # Intentando crear un producto con cantidad no entera
    # producto_invalido_cantidad = Producto("Monitor", 300, 5.5)

except ValueError as e:
    print(f"  ¡Error al crear producto! {e}")
print("-"*30)

print("\n--- 7.2. GESTIÓN DE INVENTARIO CON MANEJO DE ERRORES ---")
try:
    print("  Gestionando inventario...")
    producto_ejemplo = Producto("Auriculares", 99.99, 50)
    print(f"    Inicial: {producto_ejemplo}")

    producto_ejemplo.vender(5)
    producto_ejemplo.actualizar_cantidad(60)
    producto_ejemplo.vender(70) # Esto lanzará un ValueError por falta de stock

except ValueError as e:
    print(f"  ¡Error en la gestión de inventario! {e}")
except Exception as e:
    print(f"  Ocurrió un error inesperado: {e}")
print("-"*30)

print("\n======================================================================")
print("               FIN DE LA GUÍA DE PROGRAMACIÓN DEFENSIVA             ")
print("======================================================================")
print("\n¡Felicidades! Has completado la guía de programación defensiva en Python.")
print("Ahora tienes las herramientas para escribir código más robusto y confiable.")
print("Recuerda: anticipar errores es clave para un software de calidad.")

