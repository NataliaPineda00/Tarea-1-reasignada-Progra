class Producto:

    def __init__(self, codigo, nombre, precio, existencia):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def total_inventario(self):
        return self.precio * self.existencia

    def mostrar_informacion(self):
        print("Código:", self.codigo)
        print("Nombre:", self.nombre)
        print("Precio:", self.precio)
        print("Existencia:", self.existencia)
