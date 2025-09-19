'''
Tema: Cómo usar PIP y configurar entornos virtuales en Python
Autor: Alan
Fecha: 2025-09-18
Descripción: Este script demuestra el uso de PIP para la gestión de paquetes en Python y la configuración de entornos virtuales para aislar dependencias de proyectos.
'''

# SECCIÓN 1: INTRODUCCIÓN A PIP Y SU INSTALACIÓN
print("--- SECCIÓN 1: INTRODUCCIÓN A PIP Y SU INSTALACIÓN ---")
print("PIP es el sistema de gestión de paquetes estándar para Python. Permite instalar y gestionar paquetes de software adicionales que no forman parte de la biblioteca estándar de Python.")
print(" ") # Separación visual

# 1.1. Verificación e Instalación de PIP
print("1.1. Verificación e Instalación de PIP")
print("En sistemas basados en Debian/Ubuntu, PIP a menudo viene preinstalado con Python 3. Si no, se puede instalar así:")
print("Comando sugerido (ejecutar en terminal si es necesario): sudo apt-get install python3-pip")
print(" ") # Separación visual

# 1.2. Verificar la versión de PIP
print("1.2. Verificar la versión de PIP")
print("Es buena práctica verificar que PIP esté correctamente instalado y cuál es su versión.")
try:
    # Simulamos la ejecución de un comando de terminal
    print("Ejecutando: pip --version")
    # En un entorno real, esto se ejecutaría en la shell
    # Para este script, solo mostramos el comando y un posible resultado
    print("Resultado simulado: pip 23.0.1 from /usr/lib/python3/dist-packages/pip (python 3.10)")
except Exception as e:
    print(f"Error al verificar la versión de PIP: {e}")
print(" ") # Separación visual

# SECCIÓN 2: GESTIÓN BÁSICA DE PAQUETES CON PIP
print("--- SECCIÓN 2: GESTIÓN BÁSICA DE PAQUETES CON PIP ---")
print("PIP facilita la instalación, desinstalación y actualización de paquetes de Python.")
print(" ") # Separación visual

# 2.1. Instalación de un paquete
print("2.1. Instalación de un paquete")
print("Para instalar un paquete, se usa el comando 

 `pip install <nombre_paquete>`.")
print("Ejemplo: pip install numpy")
print(" ") # Separación visual

# 2.2. Desinstalación de un paquete
print("2.2. Desinstalación de un paquete")
print("Para desinstalar un paquete, se usa `pip uninstall <nombre_paquete>`.")
print("Ejemplo: pip uninstall numpy")
print(" ") # Separación visual

# 2.3. Actualización de un paquete
print("2.3. Actualización de un paquete")
print("Para actualizar un paquete a su última versión, se usa `pip install --upgrade <nombre_paquete>`.")
print("Ejemplo: pip install numpy --upgrade")
print(" ") # Separación visual

# 2.4. Listar paquetes instalados
print("2.4. Listar paquetes instalados")
print("El comando `pip freeze` muestra todos los paquetes instalados en el entorno actual y sus versiones.")
print("Ejecutando: pip freeze")
print("Resultado simulado: numpy==1.26.0")
print(" ") # Separación visual

# SECCIÓN 3: ENTORNOS VIRTUALES EN PYTHON
print("--- SECCIÓN 3: ENTORNOS VIRTUALES EN PYTHON ---")
print("Los entornos virtuales permiten aislar las dependencias de diferentes proyectos, evitando conflictos entre versiones de paquetes.")
print(" ") # Separación visual

# 3.1. Creación de un entorno virtual
print("3.1. Creación de un entorno virtual")
print("Se utiliza el módulo `venv` de Python para crear entornos virtuales.")
print("Comando: python -m venv <nombre_del_entorno>")
print("Ejemplo: python -m venv entorno_de_pruebas")
print("Esto creará una carpeta 'entorno_de_pruebas' con una copia de Python y PIP.")
print(" ") # Separación visual

# 3.2. Activación de un entorno virtual
print("3.2. Activación de un entorno virtual")
print("La activación del entorno virtual es crucial para que los paquetes se instalen y ejecuten dentro de él.")
print("En Windows: .\<nombre_del_entorno>\Scripts\activate")
print("En Linux/macOS: source <nombre_del_entorno>/bin/activate")
print("Ejemplo (Windows): .\entorno_de_pruebas\Scripts\activate")
print("Una vez activado, verás el nombre del entorno entre paréntesis en tu terminal.")
print(" ") # Separación visual

# 3.3. Desactivación de un entorno virtual
print("3.3. Desactivación de un entorno virtual")
print("Para salir del entorno virtual, simplemente usa el comando `deactivate`.")
print("Comando: deactivate")
print(" ") # Separación visual

# SECCIÓN 4: EJEMPLO PRÁCTICO Y MANEJO DE ERRORES
print("--- SECCIÓN 4: EJEMPLO PRÁCTICO Y MANEJO DE ERRORES ---")
print("Vamos a simular la instalación de un paquete y cómo manejar un posible error.")
print(" ") # Separación visual

# 4.1. Uso de un paquete dentro de un entorno virtual
print("4.1. Uso de un paquete dentro de un entorno virtual")
print("Una vez activado el entorno, cualquier `pip install` instalará el paquete dentro de ese entorno.")
print("Simularemos la instalación de 'pygame' y su verificación.")

try:
    print("Simulando: pip install pygame")
    # En un entorno real, esto instalaría pygame
    print("pygame instalado exitosamente (simulado).")
    print("Simulando: pip freeze")
    print("Resultado simulado: pygame==2.6.0")

    # Intentamos importar pygame para demostrar su uso
    print("Intentando importar pygame (simulado)...")
    # import pygame # Esto fallaría si no está realmente instalado
    print("pygame importado correctamente (simulado).")

except ImportError:
    print("Error: pygame no pudo ser importado. Asegúrate de que el entorno virtual esté activado y pygame instalado.")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")
print(" ") # Separación visual

# 4.2. Funcionalidad extra: Actualizar PIP dentro de un entorno
print("4.2. Funcionalidad extra: Actualizar PIP dentro de un entorno")
print("Es recomendable mantener PIP actualizado. Dentro de un entorno virtual, se puede hacer así:")
print("Comando: python -m pip install --upgrade pip")
print("Esto asegura que la versión de PIP dentro de tu entorno virtual sea la más reciente.")
print(" ") # Separación visual

print("--- FIN DEL SCRIPT ---")
print("Este script ha cubierto los fundamentos de PIP y los entornos virtuales. ¡Esperamos que te sea útil!")

