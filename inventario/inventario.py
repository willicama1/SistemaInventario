# inventario.py
from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = {}  # Diccionario: key=ID, value=Producto

    def agregar_producto(self, producto):
        if producto.id in self.productos:
            print("El producto ya existe.")
        else:
            self.productos[producto.id] = producto
            print("Producto agregado correctamente.")

    def eliminar_producto(self, id):
        if id in self.productos:
            del self.productos[id]
            print("Producto eliminado.")
        else:
            print("Producto no encontrado.")

    def actualizar_producto(self, id, cantidad=None, precio=None):
        if id in self.productos:
            if cantidad is not None:
                self.productos[id].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id].set_precio(precio)
            print("Producto actualizado.")
        else:
            print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print("No se encontraron productos con ese nombre.")

    def mostrar_productos(self):
        if self.productos:
            for p in self.productos.values():
                print(p)
        else:
            print("El inventario está vacío.")
