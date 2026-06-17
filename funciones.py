from productos import Producto

def mostrar_menu():
    print("\n===== TIENDA =====")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Actualizar existencia")
    print("5. Calcular valor total de la tienda")
    print("6. Salir")

def agregar_producto(productos):
    codigo = input("Ingrese código: ")
    nombre = input("Ingrese nombre: ")
    precio = float(input("Ingrese precio: "))
    existencia = int(input("Ingrese existencia: "))

    nuevo_producto = Producto(codigo, nombre, precio, existencia)

    productos.append(nuevo_producto)

    print("Producto agregado con exito.")


def mostrar_productos(productos):
    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    print("\nLISTA DE PRODUCTOS")
    for producto in productos:
        producto.mostrar_informacion()


def buscar_producto(productos, codigo):
    for producto in productos:
        if producto.codigo == codigo:
            return producto
    return None


def actualizar_existencia(productos):
    codigo = input("Ingrese el código del producto: ")

    producto = buscar_producto(productos, codigo)

    if producto:
        nueva_existencia = int(input("Ingrese la nueva existencia: "))
        producto.existencia = nueva_existencia
        print("Existencia actualizada con exito.")
    else:
        print("Producto no encontrado.")


def total_tienda(productos):
    total = 0

    for producto in productos:
        total += producto.total_inventario()

    print(f"\nValor total del inventario: Q{total:.2f}")
