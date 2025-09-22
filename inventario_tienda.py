class InventarioTienda:
    def __init__(self, nombre_tienda):
        self.nombre_tienda = nombre_tienda
        self.productos = []  
    def agregar_producto(self, nombre, precio, cantidad):
        
        if precio <= 0 or cantidad <= 0:
            print("El precio y la cantidad deben ser positivos.")
            return
        
        for p in self.productos:
            if p["nombre"].lower() == nombre.lower():
                p["cantidad"] += cantidad
                p["precio"] = precio  
                print(f"Se actualizó el producto '{nombre}'.")
                return
        
        self.productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
        print(f"Producto '{nombre}' agregado.")

    def vender_producto(self, nombre, cantidad):
        for p in self.productos:
            if p["nombre"].lower() == nombre.lower():
                if cantidad <= 0:
                    print("La cantidad a vender debe ser positiva.")
                    return
                if p["cantidad"] >= cantidad:
                    p["cantidad"] -= cantidad
                    print(f"Venta realizada. Quedan {p['cantidad']} unidades de '{nombre}'.")
                    return
                else:
                    print("No hay suficiente stock para esa venta.")
                    return
        print("Producto no encontrado en el inventario.")

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacío.")
            return
        print(f"\nInventario de {self.nombre_tienda}:")
        print("-"*40)
        for p in self.productos:
            print(f"Producto: {p['nombre']} | Precio: ${p['precio']} | Cantidad: {p['cantidad']}")
        print("-"*40)

    def producto_mas_caro(self):
        if not self.productos:
            print("No hay productos para evaluar.")
            return
        mas_caro = max(self.productos, key=lambda x: x["precio"])
        print(f"Producto más caro: {mas_caro['nombre']} (${mas_caro['precio']})")


def main():
    nombre_tienda = input("Ingrese el nombre de la tienda: ")
    tienda = InventarioTienda(nombre_tienda)

    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar producto")
        print("2. Vender producto")
        print("3. Ver inventario")
        print("4. Consultar producto más caro")
        print("5. Salir")
        opcion = input("Elija una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            try:
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
            except ValueError:
                print("Datos inválidos. Intente de nuevo.")
                continue
            tienda.agregar_producto(nombre, precio, cantidad)

        elif opcion == "2":
            nombre = input("Nombre del producto a vender: ")
            try:
                cantidad = int(input("Cantidad a vender: "))
            except ValueError:
                print("Cantidad inválida.")
                continue
            tienda.vender_producto(nombre, cantidad)

        elif opcion == "3":
            tienda.mostrar_inventario()

        elif opcion == "4":
            tienda.producto_mas_caro()

        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida, intente nuevamente.")


if __name__ == "__main__":
    main()
