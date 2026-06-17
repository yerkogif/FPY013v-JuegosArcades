import random
import time

# Nombre que aparecera en el menu principal del arcade
NOMBRE_DEL_JUEGO = "Metal Slug: Mision Granadas"

def mostrar_introduccion():
    print("\n" + "="*50)
    print(" *** METAL SLUG: MISSION START *** ")
    print("="*50)
    print("Soldado, has entrado en territorio enemigo.")
    print("Las tropas rebeldes bloquean el camino hacia la base.")
    print("Tu arsenal: Tu potente SHOTGUN y un suministro de GRANADAS.")
    print("="*50 + "\n")

def obtener_accion():
    print("Escoge tu ataque:")
    print("1. Disparar Shotgun (Impacto continuo y de area)")
    print("2. ¡LANZAR GRANADA! (Impacto destructivo masivo)")
    print("3. Esquivar / Cuerpo a tierra (Intentar evadir ataque)")
    
    opcion = input("Selecciona tu opcion (1, 2 o 3): ").strip()
    return opcion

# Funcion que ejecuta el bucle de la partida
def ejecutar_juego():
    mostrar_introduccion()
    
    # Estado inicial de la partida
    vida = 100
    granadas = 10
    mision = 1
    max_misiones = 5
    score = 0

    # Bucle principal del juego (avanzar por las misiones)
    while mision <= max_misiones and vida > 0:
        print(f"--- MISSION {mision} ---")
        time.sleep(1)
        
        # Enemigos aleatorios por mision
        enemigo_tipo = random.choice(["Soldado Rebelde", "Tanque Pesado", "Helicoptero de Asalto"])
        enemigo_vida = random.randint(35, 75)
        
        print(f"[ALERTA] ¡Enemigo a la vista! Un {enemigo_tipo} ({enemigo_vida} HP)")
        
        # Combate por turnos contra el enemigo actual
        while enemigo_vida > 0 and vida > 0:
            print(f"\n[ESTADO] Tu Vida: {vida}% | Granadas: {granadas} | SCORE: {score}")
            opcion = obtener_accion()
            
            if opcion == "1":
                puntos_impacto = random.randint(22, 35)  # Poder de la escopeta
                enemigo_vida -= puntos_impacto
                print(f"\n[-] ¡SHOTGUN! El disparo causa un impacto de {puntos_impacto} puntos.")
                if enemigo_vida < 0: enemigo_vida = 0
                print(f"Resistencia del enemigo restante: {enemigo_vida} HP")
            
            elif opcion == "2":
                if granadas > 0:
                    granadas -= 1
                    puntos_impacto = random.randint(45, 70)  # Granadas hacen mas impacto
                    enemigo_vida -= puntos_impacto
                    print(f"\n[-] ¡BOOM! Lanzas una granada pesada. La explosion resta {puntos_impacto} HP.")
                    if enemigo_vida < 0: enemigo_vida = 0
                    print(f"Resistencia del enemigo restante: {enemigo_vida} HP")
                else:
                    print("\n[!] ¡No te quedan granadas! El ataque fallo.")
            
            elif opcion == "3":
                if random.random() < 0.6:
                    print("\n[*] ¡Cuerpo a tierra! Esquivaste los disparos del enemigo.")
                    continue 
                else:
                    print("\n[!] Intentaste esquivar pero el fuego enemigo te alcanzo.")
            
            else:
                print("\n[!] Te quedaste recargando. Pierdes el turno.")
            
            # Turno de ataque del enemigo
            if enemigo_vida > 0:
                impacto_enemigo = random.randint(15, 28)
                vida -= impacto_enemigo
                print(f"[X] El {enemigo_tipo} ataca e impacta tu blindaje restando {impacto_enemigo}% de vida.")
        
        # Procesar fin de la mision y recompensas
        if vida > 0:
            print(f"\n*** ¡MISSION COMPLETE! Zona asegurada. ***")
            score += 500 + (granadas * 50)
            
            # Evento aleatorio para rescatar un prisionero
            if random.random() < 0.7:
                nuevas_granadas = random.randint(3, 5)
                granadas += nuevas_granadas
                print(f"[+] ¡Rescataste a un prisionero! Recibes +{nuevas_granadas} GRANADAS.")
                
            mision += 1
            print("="*50 + "\n")
            time.sleep(1.2)

    # Fin del juego e informe de resultados
    print("="*50)
    if vida > 0:
        print(" *** ALL MISSIONS ACCOMPLISHED ***")
        print("¡Felicidades! Has completado todas las misiones con exito.")
    else:
        print(" *** GAME OVER ***")
        print("Tu vehiculo fue destruido.")
        
    print(f"SCORE FINAL: {score} PUNTOS")
    print("="*50 + "\n")