# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

# Contador para regla anti-spam
forzar_seguidas = 0

# Pedir nombre del agente
nombre = input("Ingrese su nombre : ")
while not nombre.isalpha():
    nombre = input("Nombre invalido. Ingrese solo letras:: ")


print("Bienvenido agente", nombre)


# Juego principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):

    print("\n--- ESTADO ---")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)
    print("Código parcial:", codigo_parcial)

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elija una opción: ")
    while not opcion.isdigit():
        opcion = input("Ingrese un número válido: ")

    opcion = int(opcion)

    # OPCION 1
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        # Regla anti-spam
        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabó! Alarma activada.")
        
        else:
            if energia < 40:
                print("Riesgo de alarma! Elegí un número del 1 al 3")
                num = input("Número: ")
                while not num.isdigit() or int(num) < 1 or int(num) > 3:
                    num = input("Ingrese un número entre 1 y 3: ")

                if int(num) == 3:
                    alarma = True
                    print("Se activó la alarma!")
                else:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta!")
            else:
                cerraduras_abiertas += 1
                print("Cerradura abierta!")

    # OPCION 2
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0

        print("Hackeando panel...")
        for i in range(4):
            print("Paso", i+1)
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura automáticamente!")

    # OPCION 3
    elif opcion == 3:
        tiempo -= 1
        forzar_seguidas = 0

        if alarma:
            energia += 5   # 15 - 10 extra
        else:
            energia += 15

        if energia > 100:
            energia = 100

        print("Descansaste.")

    else:
        print("Opcion invalida")

# RESULTADO FINAL
print("\n--- RESULTADO ---")

if cerraduras_abiertas == 3:
    print("VICTORIA! Abriste la boveda.")
elif alarma and tiempo <= 3:
    print("DERROTA! El sistema se bloqueo por alarma.")
else:
    print("DERROTA! Te quedaste sin energía o tiempo.")