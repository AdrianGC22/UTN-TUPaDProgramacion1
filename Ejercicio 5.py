# Paso 1: Pedir nombre del gladiador
nombre = input("Ingrese el nombre del gladiado: ")

while nombre.isalpha() == False:
    print("Error: Solo se permiten letras")
    nombre = input("Ingrese el nombre del gladiador : ")

# Paso 2: Variables iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_ataque_pesado = 15
danio_enemigo = 12
turno_gladiador = True


# Paso 3: Ciclo de combate
while vida_jugador > 0 and vida_enemigo > 0:

    if turno_gladiador == True:
        print("\n--- TURNO DEL GLADIADOR ---")
        print("Vida del gladiador:", vida_jugador)
        print("Vida del enemigo:", vida_enemigo)
        print("Pociones restantes:", pociones)

        print("\nMenu de acciones:")
        print("1. Ataque Pesado")
        print("2. Rafaga Veloz")
        print("3. Curar")


        opcion = input("Ingrese una opcion: ")

        while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
            print("Error: Ingrese 1, 2 o 3")
            opcion = input("Ingrese una opcion: ")

        if opcion == "1":
            if vida_enemigo < 20:
                danio_final = danio_ataque_pesado * 1.5
            else:
                danio_final = danio_ataque_pesado

            vida_enemigo = vida_enemigo - danio_final
            print("¡Atacaste al enemigo por", danio_final, "puntos de daño!")

        elif opcion == "2":
            for i in range(3):
                if vida_enemigo > 0:
                    vida_enemigo = vida_enemigo - 5
                    print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador = vida_jugador + 30
                pociones = pociones - 1
                print("Usaste una pocion y recuperaste 30 puntos de vida")
            else:
                print("¡No quedan pociones!")

        if vida_enemigo > 0:
            print("\n--- TURNO DEL ENEMIGO ---")
            vida_jugador = vida_jugador - danio_enemigo
            print("¡El enemigo te atacó por 12 puntos de daño!")

# Paso 4: Fin del juego
print("\n--- FIN DEL JUEGO ---")

if vida_jugador > 0:
    print("¡VICTORIA!", nombre, "ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")