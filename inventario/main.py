# main.py
from inventario import Inventario
from producto import Producto
import database

def menu():
    inventario = Inventario()

    # Cargar productos desde la base de datos al iniciar
    for p in database.cargar_productos():
        inventario.agregar_producto(p)

    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar todos los productos")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            p = Producto(id, nombre, cantidad, precio)
            inventario.agregar_producto(p)
            database.guardar_producto(p)

        elif opcion == "2":
            id = input("Ingrese ID a eliminar: ")
            inventario.eliminar_producto(id)
            database.crear_tabla()  # Actualizamos la base de datos eliminando y volviendo a insertar todos
            for p in inventario.productos.values():
                database.guardar_producto(p)

        elif opcion == "3":
            id = input("Ingrese ID a actualizar: ")
            cantidad = input("Nueva cantidad (enter para no cambiar): ")
            precio = input("Nuevo precio (enter para no cambiar): ")
            inventario.actualizar_producto(id,
                                           int(cantidad) if cantidad else None,
                                           float(precio) if precio else None)
            database.crear_tabla()
            for p in inventario.productos.values():
                database.guardar_producto(p)

        elif opcion == "4":
            nombre = input("Ingrese nombre a buscar: ")
            inventario.buscar_producto(nombre)

        elif opcion == "5":
            inventario.mostrar_productos()

        elif opcion == "6":
            print("Saliendo...")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    database.crear_tabla()
    menu()
