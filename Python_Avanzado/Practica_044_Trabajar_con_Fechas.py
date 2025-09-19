
"""
Tutorial completo sobre cómo trabajar con fechas y horas en Python.
Autor: Alan
Fecha: 2025-09-18
"""

import datetime
import locale

# --- SECCIÓN 1: INTRODUCCIÓN A DATETIME Y TIME ---
print("\n" + "-" * 50)
print("SECCIÓN 1: INTRODUCCIÓN A DATETIME Y TIME")
print("-" * 50)

# 1.1. Objeto time: Representación de la hora
print("\n--- 1.1. Objeto time: Representación de la hora ---")
print("El objeto `time` en Python se utiliza para representar una hora del día, sin incluir la fecha.")

# Creación de un objeto time sin argumentos (por defecto 00:00:00)
print("\nEjemplo 1: Creación de un objeto time vacío (medianoche)")
hora_vacia = datetime.time()
print(f"Hora por defecto: {hora_vacia}")
print("Comentario: Cuando no se pasan argumentos, `time()` representa la medianoche (00:00:00).")

# Creación de un objeto time con argumentos específicos (horas, minutos, segundos, microsegundos)
print("\nEjemplo 2: Creación de un objeto time con valores específicos")
hora_especifica = datetime.time(14, 30, 20, 7577)
print(f"Hora específica: {hora_especifica}")
print("Comentario: Se pueden especificar horas (0-23), minutos (0-59), segundos (0-59) y microsegundos (0-999999).")

# Creación de un objeto time sin microsegundos
print("\nEjemplo 3: Creación de un objeto time sin microsegundos")
hora_sin_micros = datetime.time(14, 30, 20)
print(f"Hora sin microsegundos: {hora_sin_micros}")
print("Comentario: Los microsegundos son opcionales y se asumen como 0 si no se proporcionan.")

# Acceso a los atributos del objeto time
print("\nEjemplo 4: Acceso a los atributos de un objeto time")
print(f"Hora: {hora_especifica.hour}")
print(f"Minutos: {hora_especifica.minute}")
print(f"Segundos: {hora_especifica.second}")
print(f"Microsegundos: {hora_especifica.microsecond}")
print("Comentario: Los atributos `hour`, `minute`, `second` y `microsecond` permiten acceder a las partes individuales de la hora.")

# --- SECCIÓN 2: TRABAJANDO CON FECHAS (OBJETO DATE) ---
print("\n" + "-" * 50)
print("SECCIÓN 2: TRABAJANDO CON FECHAS (OBJETO DATE)")
print("-" * 50)

# 2.1. Objeto date: Representación de la fecha
print("\n--- 2.1. Objeto date: Representación de la fecha ---")
print("El objeto `date` en Python se utiliza para representar una fecha (año, mes, día), sin incluir la hora.")

# Creación de un objeto date con argumentos específicos
print("\nEjemplo 5: Creación de un objeto date con valores específicos")
fecha_especifica = datetime.date(2027, 12, 20)
print(f"Fecha específica: {fecha_especifica}")
print("Comentario: Se deben especificar año, mes (1-12) y día (1-31, dependiendo del mes y año).")

# Acceso a los atributos del objeto date
print("\nEjemplo 6: Acceso a los atributos de un objeto date")
print(f"Año: {fecha_especifica.year}")
print(f"Mes: {fecha_especifica.month}")
print(f"Día: {fecha_especifica.day}")
print("Comentario: Los atributos `year`, `month` y `day` permiten acceder a las partes individuales de la fecha.")

# Obtener la fecha actual
print("\nEjemplo 7: Obtener la fecha actual del sistema")
fecha_hoy = datetime.date.today()
print(f"Fecha de hoy: {fecha_hoy}")
print("Comentario: `datetime.date.today()` es un método conveniente para obtener la fecha actual del sistema.")

# --- SECCIÓN 3: FECHA Y HORA COMBINADAS (OBJETO DATETIME) ---
print("\n" + "-" * 50)
print("SECCIÓN 3: FECHA Y HORA COMBINADAS (OBJETO DATETIME)")
print("-" * 50)

# 3.1. Objeto datetime: Representación completa de fecha y hora
print("\n--- 3.1. Objeto datetime: Representación completa de fecha y hora ---")
print("El objeto `datetime` combina la información de `date` y `time`, representando un punto específico en el tiempo.")

# Obtener la fecha y hora actuales
print("\nEjemplo 8: Obtener la fecha y hora actuales del sistema")
hora_actual = datetime.datetime.now()
print(f"Fecha y hora actuales: {hora_actual}")
print("Comentario: `datetime.datetime.now()` proporciona la fecha y hora exactas en el momento de la ejecución.")

# Creación de un objeto datetime con valores específicos
print("\nEjemplo 9: Creación de un objeto datetime con valores específicos")
fecha_hora_especifica = datetime.datetime(2025, 9, 18, 10, 30, 0, 123456)
print(f"Fecha y hora específicas: {fecha_hora_especifica}")
print("Comentario: Se pueden combinar todos los argumentos de `date` y `time` para crear un `datetime`.")

# Acceso a los atributos del objeto datetime
print("\nEjemplo 10: Acceso a los atributos de un objeto datetime")
print(f"Año: {fecha_hora_especifica.year}")
print(f"Mes: {fecha_hora_especifica.month}")
print(f"Día: {fecha_hora_especifica.day}")
print(f"Hora: {fecha_hora_especifica.hour}")
print(f"Minutos: {fecha_hora_especifica.minute}")
print(f"Segundos: {fecha_hora_especifica.second}")
print(f"Microsegundos: {fecha_hora_especifica.microsecond}")
print("Comentario: Un objeto `datetime` tiene acceso a todos los atributos de `date` y `time`.")

# --- SECCIÓN 4: FORMATEO DE FECHAS Y HORAS (STRFTIME) ---
print("\n" + "-" * 50)
print("SECCIÓN 4: FORMATEO DE FECHAS Y HORAS (STRFTIME)")
print("-" * 50)

# 4.1. Método strftime(): Convertir datetime a cadena formateada
print("\n--- 4.1. Método strftime(): Convertir datetime a cadena formateada ---")
print("El método `strftime()` permite formatear objetos `datetime` en cadenas de texto con un formato personalizado.")

# Formateo básico de fecha
print("\nEjemplo 11: Formateo básico de fecha")
fecha_actual = datetime.datetime.now()
fecha_formateada_basica = fecha_actual.strftime("%Y-%m-%d")
print(f"Fecha actual formateada (YYYY-MM-DD): {fecha_formateada_basica}")
print("Comentario: `%Y` para año completo, `%m` para mes numérico, `%d` para día del mes.")

# Formateo completo con día de la semana y mes en texto
print("\nEjemplo 12: Formateo completo con día de la semana y mes en texto")
fecha_formateada_completa = fecha_actual.strftime("%A, %d de %B de %Y a las %H:%M")
print(f"Fecha y hora formateadas: {fecha_formateada_completa}")
print("Comentario: `%A` para día de la semana, `%B` para mes completo, `%H` para hora (24h), `%M` para minutos.")

# Manejo de locales para nombres de días y meses en español
print("\nEjemplo 13: Formateo con locale en español")
# Intentamos establecer el locale a español. Puede variar según el sistema operativo.
try:
    locale.setlocale(locale.LC_ALL, "es_ES.UTF-8") # Para sistemas Linux/macOS
except locale.Error:
    try:
        locale.setlocale(locale.LC_ALL, "Spanish_Spain.1252") # Para sistemas Windows
    except locale.Error:
        print("Advertencia: No se pudo establecer el locale a español. Los nombres de días/meses pueden estar en inglés.")

fecha_ahora = datetime.datetime.now()
fecha_formateada_es = fecha_ahora.strftime("%A, %d de %B de %Y a las %H:%M").capitalize()
print(f"Fecha y hora en español: {fecha_formateada_es}")
print("Comentario: `locale.setlocale()` permite cambiar el idioma para el formateo de fechas y horas. `.capitalize()` para la primera letra en mayúscula.")

# --- SECCIÓN 5: CONVERSIÓN DE CADENAS A DATETIME (STRPTIME) ---
print("\n" + "-" * 50)
print("SECCIÓN 5: CONVERSIÓN DE CADENAS A DATETIME (STRPTIME)")
print("-" * 50)

# 5.1. Método strptime(): Convertir cadena a objeto datetime
print("\n--- 5.1. Método strptime(): Convertir cadena a objeto datetime ---")
print("El método `strptime()` es el inverso de `strftime()`; convierte una cadena de texto en un objeto `datetime`.")

# Conversión de cadena simple
print("\nEjemplo 14: Conversión de una cadena de fecha simple")
cadena_fecha = "2023-01-15"
formato = "%Y-%m-%d"
fecha_desde_cadena = datetime.datetime.strptime(cadena_fecha, formato)
print(f"Cadena original: '{cadena_fecha}'")
print(f"Objeto datetime resultante: {fecha_desde_cadena}")
print("Comentario: Es crucial que el formato proporcionado coincida exactamente con la estructura de la cadena.")

# Conversión de cadena con hora
print("\nEjemplo 15: Conversión de una cadena de fecha y hora")
cadena_fecha_hora = "2024-02-27 16:35:00"
formato_hora = "%Y-%m-%d %H:%M:%S"
fecha_hora_desde_cadena = datetime.datetime.strptime(cadena_fecha_hora, formato_hora)
print(f"Cadena original: '{cadena_fecha_hora}'")
print(f"Objeto datetime resultante: {fecha_hora_desde_cadena}")
print("Comentario: Incluir todos los componentes de la fecha y hora en el formato.")

# Manejo de errores en strptime
print("\nEjemplo 16: Manejo de errores al convertir cadenas (ValueError)")
cadena_erronea = "15-01-2023" # Formato incorrecto para %Y-%m-%d
formato_correcto = "%Y-%m-%d"

try:
    datetime.datetime.strptime(cadena_erronea, formato_correcto)
except ValueError as e:
    print(f"Error al convertir '{cadena_erronea}': {e}")
    print("Comentario: Un `ValueError` se produce si la cadena no coincide con el formato esperado.")

# --- SECCIÓN 6: OPERACIONES CON FECHAS Y HORAS (TIMEDELTA) ---
print("\n" + "-" * 50)
print("SECCIÓN 6: OPERACIONES CON FECHAS Y HORAS (TIMEDELTA)")
print("-" * 50)

# 6.1. Objeto timedelta: Diferencias entre fechas y horas
print("\n--- 6.1. Objeto timedelta: Diferencias entre fechas y horas ---")
print("El objeto `timedelta` representa una duración, la diferencia entre dos objetos `date`, `time` o `datetime`.")

# Creación de un timedelta
print("\nEjemplo 17: Creación de un objeto timedelta")
diferencia = datetime.timedelta(days=7, hours=3, minutes=15)
print(f"Diferencia de tiempo: {diferencia}")
print("Comentario: Se pueden especificar días, segundos, microsegundos, milisegundos, minutos, horas y semanas.")

# Suma y resta de fechas con timedelta
print("\nEjemplo 18: Sumar y restar timedelta a un datetime")
fecha_inicio = datetime.datetime(2025, 1, 1, 10, 0, 0)
print(f"Fecha de inicio: {fecha_inicio}")

fecha_futura = fecha_inicio + diferencia
print(f"Fecha futura (+7 días, 3h, 15min): {fecha_futura}")

fecha_pasada = fecha_inicio - datetime.timedelta(weeks=2)
print(f"Fecha pasada (-2 semanas): {fecha_pasada}")
print("Comentario: Los objetos `timedelta` son útiles para realizar aritmética de fechas y horas.")

# Cálculo de la diferencia entre dos datetimes
print("\nEjemplo 19: Calcular la diferencia entre dos objetos datetime")
fecha1 = datetime.datetime(2025, 9, 1, 12, 0, 0)
fecha2 = datetime.datetime(2025, 9, 18, 14, 30, 0)

diferencia_entre_fechas = fecha2 - fecha1
print(f"Fecha 1: {fecha1}")
print(f"Fecha 2: {fecha2}")
print(f"Diferencia: {diferencia_entre_fechas}")
print(f"Días de diferencia: {diferencia_entre_fechas.days}")
print("Comentario: La resta de dos objetos `datetime` resulta en un objeto `timedelta`.")

# --- SECCIÓN 7: FUNCIONALIDADES EXTRA Y MEJORES PRÁCTICAS ---
print("\n" + "-" * 50)
print("SECCIÓN 7: FUNCIONALIDADES EXTRA Y MEJORES PRÁCTICAS")
print("-" * 50)

# 7.1. Comparación de objetos datetime
print("\n--- 7.1. Comparación de objetos datetime ---")
print("Los objetos `datetime` se pueden comparar directamente usando operadores de comparación.")

print("\nEjemplo 20: Comparación de fechas")
date1 = datetime.datetime(2025, 1, 1)
date2 = datetime.datetime(2025, 1, 2)
date3 = datetime.datetime(2025, 1, 1)

print(f"Fecha 1: {date1}")
print(f"Fecha 2: {date2}")
print(f"Fecha 3: {date3}")

print(f"¿Fecha 1 < Fecha 2? {date1 < date2}")
print(f"¿Fecha 1 == Fecha 3? {date1 == date3}")
print(f"¿Fecha 2 > Fecha 3? {date2 > date3}")
print("Comentario: Útil para ordenar eventos o verificar rangos de tiempo.")

# 7.2. Obtener el número de semana del año
print("\n--- 7.2. Obtener el número de semana del año ---")
print("El método `isocalendar()` puede proporcionar el número de semana ISO del año.")

print("\nEjemplo 21: Número de semana")
fecha_ejemplo = datetime.date(2025, 9, 18)
iso_calendar = fecha_ejemplo.isocalendar()
print(f"Fecha: {fecha_ejemplo}")
print(f"Año ISO: {iso_calendar[0]}, Semana ISO: {iso_calendar[1]}, Día ISO: {iso_calendar[2]}")
print("Comentario: `isocalendar()` devuelve una tupla (año, semana, día de la semana ISO).")

# 7.3. Timestamps (época Unix)
print("\n--- 7.3. Timestamps (época Unix) ---")
print("Un timestamp es el número de segundos transcurridos desde la Época Unix (1 de enero de 1970, 00:00:00 UTC).")

print("\nEjemplo 22: Convertir datetime a timestamp y viceversa")
fecha_actual_ts = datetime.datetime.now()

timestamp = fecha_actual_ts.timestamp()
print(f"Datetime actual: {fecha_actual_ts}")
print(f"Timestamp (segundos desde la época): {timestamp}")

fecha_desde_timestamp = datetime.datetime.fromtimestamp(timestamp)
print(f"Datetime reconstruido desde timestamp: {fecha_desde_timestamp}")
print("Comentario: Los timestamps son útiles para almacenar fechas en bases de datos o para cálculos de duración entre sistemas.")

# 7.4. Zonas horarias (tzinfo)
print("\n--- 7.4. Zonas horarias (tzinfo) ---")
print("Para trabajar con zonas horarias, es recomendable usar la librería `pytz` o el módulo `zoneinfo` (Python 3.9+).")
print("\nEjemplo 23: Demostración de fechas sin zona horaria (naive) vs. con zona horaria (aware)")

# Fecha y hora naive (sin información de zona horaria)
naive_dt = datetime.datetime.now()
print(f"Datetime Naive: {naive_dt} (tzinfo: {naive_dt.tzinfo})")

# Para fechas aware, necesitaríamos una librería externa como pytz o zoneinfo
# Por simplicidad, este ejemplo solo muestra la diferencia conceptual.
print("Comentario: Los objetos `datetime` 'naive' no tienen información de zona horaria, lo que puede llevar a errores en aplicaciones globales. Es mejor usar objetos 'aware' con información de zona horaria.")

print("\n" + "-" * 50)
print("FIN DEL TUTORIAL")
print("-" * 50)

