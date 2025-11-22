import csv   # Importamos la librería csv para leer y escribir archivos .csv

# Lista donde se guardarán todos los productos como diccionarios
inventario = []


# ============================
# 1. AGREGAR PRODUCTO
# ============================
def agregar_producto():
    """Función para agregar un producto al inventario"""

    # Pedimos los datos del producto al usuario dentro de un try/except por seguridad
    try:
        nombre = input("Ingrese el nombre del producto: ")

        # Convertimos precio a float para permitir decimales
        precio = float(input("Ingrese el precio del producto: "))

        # Convertimos cantidad a entero
        cantidad = int(input("Ingrese la cantidad del producto: "))

        # Validación: precio y cantidad NO pueden ser negativos
        if precio < 0 or cantidad < 0:
            print("El precio y la cantidad deben ser números positivos.")
            return

        # Cada producto será un diccionario
        producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }

        # Guardamos el producto en la lista inventario
        inventario.append(producto)

        print(f"Producto '{nombre}' agregado correctamente.")

    except ValueError:
        # Si el usuario ingresa un texto donde debería ir un número
        print("Error: ingrese valores numéricos válidos.")


# ============================
# 2. MOSTRAR INVENTARIO
# ============================
def mostrar_inventario():
    """Muestra todos los productos registrados"""

    if not inventario:
        print("El inventario está vacío.")
        return

    # Recorremos la lista e imprimimos cada producto
    for producto in inventario:
        print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")


# ============================
# 3. CALCULAR ESTADÍSTICAS
# ============================
def calcular_estadisticas():
    """Calcula valor total y cantidad de productos"""

    if not inventario:
        print("No hay productos para calcular estadísticas.")
        return

    total_valor = 0     # Acumula precio * cantidad
    total_cantidad = 0  # Acumula unidades totales

    # Recorremos todo el inventario
    for producto in inventario:
        total_valor += producto["precio"] * producto["cantidad"]
        total_cantidad += producto["cantidad"]

    print(f"Valor total del inventario: {total_valor}")
    print(f"Cantidad total de unidades: {total_cantidad}")


# ============================
# 4. GUARDAR INVENTARIO EN CSV
# ============================
def guardar_csv():
    """Guarda el inventario en un archivo CSV"""

    try:
        # Abrimos archivo CSV en modo escritura
        with open("inventario.csv", "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=["nombre", "precio", "cantidad"])

            escritor.writeheader()  # Escribe: nombre, precio, cantidad

            # Escribimos cada producto como fila
            for producto in inventario:
                escritor.writerow(producto)

        print("Inventario guardado en 'inventario.csv'.")

    except Exception as e:
        print(f"Error al guardar el archivo CSV: {e}")


# ============================
# 5. CARGAR INVENTARIO DESDE CSV
# ============================
def cargar_csv():
    """Carga los datos desde un archivo CSV"""

    try:
        with open("inventario.csv", "r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            # Limpiamos inventario antes de cargar para evitar duplicación
            inventario.clear()

            for fila in lector:
                # Convertimos precio y cantidad a sus tipos correctos
                fila["precio"] = float(fila["precio"])
                fila["cantidad"] = int(fila["cantidad"])
                inventario.append(fila)

        print("Inventario cargado correctamente.")

    except FileNotFoundError:
        print("El archivo 'inventario.csv' no existe.")
    except Exception as e:
        print(f"Error al cargar el archivo CSV: {e}")


# ============================
# 6. MENÚ PRINCIPAL
# ============================
def menu():
    """Menú interactivo del programa"""

    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Calcular estadísticas")
        print("4. Guardar inventario en CSV")
        print("5. Cargar inventario desde CSV")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            calcular_estadisticas()
        elif opcion == "4":
            guardar_csv()
        elif opcion == "5":
            cargar_csv()
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intente nuevamente.")


# ============================
# Ejecutamos el menú
# ============================
menu()
