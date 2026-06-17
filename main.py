from funciones import ( mostrar_menu, agregar_producto, mostrar_productos, buscar_producto, actualizar_existencia, total_tienda)

productos = []

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto(productos)

    elif opcion == "2":
        mostrar_productos(productos)

    elif opcion == "3":
        codigo = input("Ingrese el código a buscar: ")

        producto = buscar_producto(productos, codigo)

        if producto:
            print("\nProducto encontrado:")
            producto.mostrar_informacion()
        else:
            print("Producto no encontrado.")

    elif opcion == "4":
        actualizar_existencia(productos)

    elif opcion == "5":
        total_tienda(productos)

    elif opcion == "6":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida. Intente nuevamente.")