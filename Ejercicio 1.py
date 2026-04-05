
# Pedir nombre del cliente
nombre = input("Clientee: ")

while nombre == "" or nombre.isalpha() == False:
    print("Error. Ingresar solo letras y no dejar vacio.")
    nombre = input("Cliente: ")


# Pedir cantidad de productos
cantidad = input("cantidad de productos: ")

while cantidad.isdigit() == False or int(cantidad) <= 0:
    print("Error. Ingresá un numero entero positivo mayor a 0.")
    cantidad = input("Cantidad de productos : ")

cantidad = int(cantidad)

total_sin_descuento  = 0
total_con_descuento = 0

# Pedir datos de cada producto
for i in range(1, cantidad + 1):
    precio = input("Producto " + str(i) + " - Precio: ")

    while precio.isdigit() == False:
        print("Error. Ingresá un número entero positivo.")
        precio = input("Producto " + str(i) + " - Precio: ")

    precio = int(precio)

    descuento = input("Descuento (S/N): ")

    while descuento.lower() != "s" and descuento.lower() != "n":
        print("Error. Ingresá solamente S o N.")
        descuento = input("Descuento (S/N): ")

    total_sin_descuento = total_sin_descuento + precio

    if descuento.lower() == "s":
        precio_final = precio - (precio * 0.10)
    else:
        precio_final = precio

    total_con_descuento = total_con_descuento + precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

# Mostrar resultados
print()
print("Total sin descuentos: $" + str(total_sin_descuento))
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahhorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")