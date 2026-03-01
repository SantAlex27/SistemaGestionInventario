from modules.inventario_log import Inventario
from modules.producto import Producto


def mostrar_menu():
    inv = Inventario()
    while True:
        print("\n--- SISTEMA DE GESTIÓN DE INVENTARIO ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Ver todo | 6. Salir")
        opc = input("Seleccione: ")

        if opc == "1":
            id_p = input("ID único: ")
            nom = input("Nombre: ")
            try:
                cant = int(input("Cantidad: "))
                prec = float(input("Precio: "))
                inv.añadir_producto(Producto(id_p, nom, cant, prec))
            except ValueError:
                print("Error: Cantidad y precio deben ser números.")

        elif opc == "2":
            inv.eliminar_producto(input("ID a eliminar: "))

        elif opc == "3":
            id_p = input("ID a actualizar: ")
            try:
                c = input("Nueva cantidad (vacío para omitir): ")
                p = input("Nuevo precio (vacío para omitir): ")
                inv.actualizar_producto(id_p, int(c) if c else None, float(p) if p else None)
            except ValueError:
                print("Error en los datos ingresados.")

        elif opc == "4":
            resultados = inv.buscar_nombre(input("Nombre a buscar: "))
            for r in resultados: print(r)

        elif opc == "5":
            for p in inv.productos.values(): print(p)

        elif opc == "6":
            print("Saliendo...");
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    mostrar_menu()