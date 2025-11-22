# Solicitar el nombre del producto
name = input("Nombre del producto: ")

# Validar que el precio sea un número válido
while True:
    try: # entra del bluque 
        precio = float(input("Precio del producto: "))
        break # Cierra el bluque 
    except ValueError:
        print("Por favor, ingresa un número válido para el precio.")

# Validar que la cantidad sea un número entero válido
while True:
    try:
        cantidad = int(input("Cantidad del producto: "))
        break
    except ValueError: # se la persona ingrese valor diferente 
        print("Por favor, ingresa un número válido para la cantidad.")

# Calcular el costo total
costo_total = precio * cantidad 

# Mostrar el resultado
print(f"\nEl producto '{name}' tiene un costo total de: ${costo_total}")