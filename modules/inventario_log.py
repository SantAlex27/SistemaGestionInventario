import os
from modules.producto import Producto


class Inventario:
    def __init__(self, nombre_archivo="inventario.txt"):
        self.nombre_archivo = nombre_archivo
        self.productos = {}  # Diccionario para búsqueda rápida por ID
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.nombre_archivo):
                with open(self.nombre_archivo, 'w') as f: pass
                return

            with open(self.nombre_archivo, 'r') as f:
                for linea in f:
                    datos = linea.strip().split(',')
                    if len(datos) == 4:
                        id_p, nom, cant, prec = datos
                        self.productos[id_p] = Producto(id_p, nom, int(cant), float(prec))
        except (FileNotFoundError, PermissionError) as e:
            print(f"Error de acceso al archivo: {e}")
        except ValueError:
            print("Aviso: Formato de datos incorrecto en el archivo.")

    def guardar_en_archivo(self):
        try:
            with open(self.nombre_archivo, 'w') as f:
                for p in self.productos.values():
                    f.write(p.a_linea_texto() + '\n')
        except PermissionError:
            print("Error: No se pudo escribir en el archivo (Permiso denegado).")

    def añadir_producto(self, producto):
        if producto.id_producto in self.productos:
            print("El ID ya existe.")
        else:
            self.productos[producto.id_producto] = producto
            self.guardar_en_archivo()
            print("Producto guardado exitosamente.")

    def eliminar_producto(self, id_p):
        if id_p in self.productos:
            del self.productos[id_p]
            self.guardar_en_archivo()
            print("Producto eliminado.")
        else:
            print("ID no encontrado.")

    def actualizar_producto(self, id_p, cant=None, prec=None):
        if id_p in self.productos:
            if cant is not None: self.productos[id_p].cantidad = cant
            if prec is not None: self.productos[id_p].precio = prec
            self.guardar_en_archivo()
            print("Producto actualizado.")
        else:
            print("No existe ese producto.")

    def buscar_nombre(self, nombre):
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        return encontrados