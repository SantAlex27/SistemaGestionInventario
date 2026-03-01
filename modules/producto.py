class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id_producto} | Nombre: {self.nombre} | Stock: {self.cantidad} | Precio: ${self.precio:.2f}"

    def a_linea_texto(self):
        return f"{self.id_producto},{self.nombre},{self.cantidad},{self.precio}"