
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

# Nombre operador
operador = input("Nombre del operador: ")

while operador == "" or operador.isalpha() == False:
    print("Error. Solo letras.")
    operador = input("Nombre del operador: ")

opcion = ""

while opcion != "5":
    print()
    print("1) Reservar  2) Cancelar  3) Ver día  4) Resumen  5) Salir")
    opcion = input("Opción: ")

    if opcion.isdigit() == False:
        print("Error: ingrese número.")
    else:
        opcion = int(opcion)

        if opcion < 1 or opcion > 5:
            print("Error: fuera de rango.")

        # 1) RESERVAR
        elif opcion == 1:
            dia = input("Día (1=Lunes, 2=Martes): ")

            while dia != "1" and dia != "2":
                print("Error.")
                dia = input("Día (1=Lunes, 2=Martes): ")

            nombre = input("Nombre paciente: ")

            while nombre == "" or nombre.isalpha() == False:
                print("Error. Solo letras.")
                nombre = input("Nombre paciente: ")

            # LUNES
            if dia == "1":
                if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                    print("Ya existe ese turno.")
                else:
                    if lunes1 == "":
                        lunes1 = nombre
                        print("Turno asignado.")
                    elif lunes2 == "":
                        lunes2 = nombre
                        print("Turno asignado.")
                    elif lunes3 == "":
                        lunes3 = nombre
                        print("Turno asignado.")
                    elif lunes4 == "":
                        lunes4 = nombre
                        print("Turno asignado.")
                    else:
                        print("No hay turnos disponibles.")

            # MARTES
            else:
                if nombre == martes1 or nombre == martes2 or nombre == martes3:
                    print("Ya existe ese turno.")
                else:
                    if martes1 == "":
                        martes1 = nombre
                        print("Turno asignado.")
                    elif martes2 == "":
                        martes2 = nombre
                        print("Turno asignado.")
                    elif martes3 == "":
                        martes3 = nombre
                        print("Turno asignado.")
                    else:
                        print("No hay turnos disponibles.")

        # 2) CANCELAR
        elif opcion == 2:
            dia = input("Día (1=Lunes, 2=Martes): ")

            while dia != "1" and dia != "2":
                print("Error.")
                dia = input("Día (1=Lunes, 2=Martes): ")

            nombre = input("Nombre paciente: ")

            while nombre == "" or nombre.isalpha() == False:
                print("Error.")
                nombre = input("Nombre paciente: ")

            encontrado = False

            if dia == "1":
                if lunes1 == nombre:
                    lunes1 = ""
                    encontrado = True
                elif lunes2 == nombre:
                    lunes2 = ""
                    encontrado = True
                elif lunes3 == nombre:
                    lunes3 = ""
                    encontrado = True
                elif lunes4 == nombre:
                    lunes4 = ""
                    encontrado = True

            else:
                if martes1 == nombre:
                    martes1 = ""
                    encontrado = True
                elif martes2 == nombre:
                    martes2 = ""
                    encontrado = True
                elif martes3 == nombre:
                    martes3 = ""
                    encontrado = True

            if encontrado:
                print("Turno cancelado.")
            else:
                print("No se encontró ese turno.")

        # 3) VER DÍA
        elif opcion == 3:
            dia = input("Día (1=Lunes, 2=Martes): ")

            while dia != "1" and dia != "2":
                print("Error.")
                dia = input("Día (1=Lunes, 2=Martes): ")

            if dia == "1":
                print("Lunes:")
                print("1:", lunes1 if lunes1 != "" else "libre")
                print("2:", lunes2 if lunes2 != "" else "libre")
                print("3:", lunes3 if lunes3 != "" else "libre")
                print("4:", lunes4 if lunes4 != "" else "libre")
            else:
                print("Martes:")
                print("1:", martes1 if martes1 != "" else "libre")
                print("2:", martes2 if martes2 != "" else "libre")
                print("3:", martes3 if martes3 != "" else "libre")

        # 4) RESUMEN
        elif opcion == 4:
            ocupados_lunes = 0
            ocupados_martes = 0

            if lunes1 != "":
                ocupados_lunes += 1
            if lunes2 != "":
                ocupados_lunes += 1
            if lunes3 != "":
                ocupados_lunes += 1
            if lunes4 != "":
                ocupados_lunes += 1

            if martes1 != "":
                ocupados_martes += 1
            if martes2 != "":
                ocupados_martes += 1
            if martes3 != "":
                ocupados_martes += 1

            print("Lunes -> Ocupados:", ocupados_lunes, "Disponibles:", 4 - ocupados_lunes)
            print("Martes -> Ocupados:", ocupados_martes, "Disponibles:", 3 - ocupados_martes)

            if ocupados_lunes > ocupados_martes:
                print("Día con más turnos: Lunes")
            elif ocupados_martes > ocupados_lunes:
                print("Día con más turnos: Martes")
            else:
                print("Empate")

        # 5) SALIR
        elif opcion == 5:
            print("Sistema cerrado.")