# Archivo: juegos/yerko_iraira.py
import random

# 1. El nombre obligatorio que leerá el menú del Arcade del profesor
NOMBRE_DEL_JUEGO = "Adivina el Número Secreto (Por: Yerko Iraira)"

# 2. La función obligatoria que arrancará el juego
def ejecutar_juego():
    print("\n" + "="*40)
    print(" ¡BIENVENIDO A ADIVINA EL NÚMERO SECRETO! ")
    print("="*40)
    print("He pensado un número entre 1 y 50.")
    print("Tienes 5 intentos para adivinarlo. ¡Buena suerte!\n")
    
    # La computadora elige un número al azar entre 1 y 50
    numero_secreto = random.randint(1, 50)
    intentos_maximos = 5
    
    for intento in range(1, intentos_maximos + 1):
        try:
            intento_usuario = int(input(f"Intento {intento}/{intentos_maximos} -> Ingresa tu número: "))
        except ValueError:
            print("❌ Por favor, ingresa un número válido (entero).\n")
            continue
            
        if intento_usuario == numero_secreto:
            print(f"\n🎉 ¡Felicidades Yerko! Adivinaste el número en el intento {intento}. ¡Ganaste!")
            print("="*40 + "\n")
            return # Termina el juego porque ganaste
        elif intento_usuario < numero_secreto:
            print("💡 El número secreto es MÁS ALTO.\n")
        else:
            print("💡 El número secreto es MÁS BAJO.\n")
            
    print(f"💥 Te quedaste sin intentos. El número secreto era: {numero_secreto}")
    print("Suerte para la próxima.\n" + "="*40 + "\n")