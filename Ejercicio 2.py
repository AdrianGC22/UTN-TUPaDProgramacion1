
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

# Log in
while intentos < 3 and acceso == False:
    intentos = intentos + 1

    print("Intento", str(intentos) + "/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales invalidas.")

if acceso == False:
    print("Cuenta bloqueada.")

else:
    opcion = ""

    while opcion != "4":
        print()
        print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")

        
        if opcion.isdigit() == False:
            print("Error: ingrese un número válido.")
        else:
            opcion_num = int(opcion)

            
            if opcion_num < 1 or opcion_num > 4:
                print("Error: opción fuera de rango.")
            else:
                # OPCIÓN 1
                if opcion == "1":
                    print("Inscripto")

                # OPCIÓN 2
                elif opcion == "2":
                    nueva_clave = input("Nueva clave: ")

                    if len(nueva_clave) < 6:
                        print("Error: mínimo 6 caracteres.")
                    else:
                        confirmar = input("Confirmar clave: ")

                        if nueva_clave == confirmar:
                            clave_correcta = nueva_clave
                            print("Clave actualizada correctamente.")
                        else:
                            print("Error: las claves no coinciden.")

                # OPCIÓN 3
                elif opcion == "3":
                    print("Seguí adelante, no te rindas!")

                # OPCIÓN 4
                elif opcion == "4":
                    print("Saliendo del sistema...")