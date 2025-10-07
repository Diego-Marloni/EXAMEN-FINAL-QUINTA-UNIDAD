inventario = {
    "P001": {"nombre": "Teclado", "precio": 350.0, "cantidad": 10},
    "P002": {"nombre": "Ratón", "precio": 150.0, "cantidad": 25},
    "P003": {"nombre": "Monitor", "precio": 2500.0, "cantidad": 7},
    "P004": {"nombre": "Impresora", "precio": 1800.0, "cantidad": 5},
    "P005": {"nombre": "Memoria USB", "precio": 120.0, "cantidad": 40}
}


"""FUNCIONES DE APOYO"""
def force_int(message):
    while True:
        try:
            num = int(input(message))
            assert num >= 0
            break
        except AssertionError:
            print("Ingresa un numero positivo porfavor.")
        except:
            print("Ingresa un numero entero porfavor.")
    return num

def force_float(message):
    while True:
        try:
            num = float(input(message))
            assert num > 0
            break
        except AssertionError:
            print("Ingresa un numero positivo porfavor.")
        except:
            print("Ingresa un numero entero porfavor.")
    return num

def force_message(message):
    while True:
        try:
            data = input(message)
            
            break
        except:
            print("Ingresa valor valido porfavor.")
    return data

def encabezados(word, mid, center):#declaracion de funcion
    print(">>>" * 1 + "=====" * mid + "<<<" * 1)#impresion de encabezado superior
    print(" " * center + f"{word}")#impresion de encabezado medio
    print(">>>" * 1 + "=====" * mid + "<<<" * 1)#impresion de encabezado bajo


""" FUNCIONES DEL MENU PRINCIPAL """
def menu():
    op = 0
    while op < 1 or op > 6:
        encabezados("MENÚ INTELAF", 5, 5)
        print("1.Impresion de productos")
        print("2.Consultar producto(solo busqueda con codigo)")
        print("3.Eliminar producto(solo busqueda con codigo)")
        print("4.Agregar producto nuevo")
        print("5.Actualizar producto(solo busqueda con codigo)")
        print("6.Salir")
        op = force_int("Que opción deseas seleccionar?: ")
    return op

""" FUNCION OPCIÓN 1 """
def impresion_productos():
    for code,details in inventario.items():
        print(f"\n- PRODUCTO {code} -")
        for key,value in details.items():
            print(f"{key} : {value}")

""" FUNCION OPCIÓN 2 """
def consultar_producto():
    print("***** MENÚ CONSULTAS ****")
    times = force_int("Cuantos Producto consultaras hoy?: ")
    if times >= 1:
        for i in range(times):
            product_code = force_message("Ingresa el codigo de producto: ").strip().upper()
            if product_code in inventario:
                print(f"\n- PRODUCTO {product_code} -")
                details = inventario[product_code]
                for key,value in details.items():
                    print(f"{key} : {value}")
            else:
                print("Losentimos, ese producto no existe.")
    elif times == 0:
        print("No consultaras ningun producto.")

""" FUNCION OPCIÓN 3 """
def eliminar_producto():
    print("***** MENÚ PARA ELIMINAR ****")
    times = force_int("Cuantos Producto eliminaras hoy?: ")
    if times >= 1:
        for i in range(times):
            product_code = force_message("Ingresa el codigo de producto que eliminaras: ").strip().upper()
            if product_code in inventario:
                del inventario[product_code]
                print("Producto Eliminado Exitosamente")
                print("A continuacion se imprimiran los productos actuales disponibles")
                impresion_productos()
    elif times == 0:
        print("No eliminaras ningun producto.")

""" FUNCION OPCIÓN 4 """
def agregar_producto():
    print("***** MENÚ PARA AGREGAR ****")
    times = force_int("Cuantos Producto agregaras hoy?: ")
    if times >= 1:
        for i in range(times):
            details = {}
            product_code = force_message("Ingresa el codigo del producto que agregaras (EJMEPLO: P001): ").strip().upper()
            if product_code in inventario:
                print("Ya existe un producto con ese codigo")
            else:
                name = force_message("Ingresa el nombre del producto nuevo: ")
                price = force_float("Ingresa el precio del producto nuevo: ")
                amount = force_int("Ingresa la cantidad que se tiene del producto nuevo")
                details["nombre"] = name
                details["precio"] = price
                details["cantidad"] = amount
                print("\nEl producto fue agregado correctamente")
                inventario[product_code] = details
    elif times == 0:
        print("No agregaras ningun producto.")

""" FUNCION OPCIÓN 5 """
def actualizar_producto():
    print("***** MENÚ PARA ACTUALIZAR PRODUCTO ****")
    times = force_int("Cuantos Producto actualizaras hoy?: ")
    if times >= 1:
        for i in range(times):
            details = {}
            product_code = force_message("Ingresa el codigo del producto que quieres actualizar: ").strip().upper()
            del inventario[product_code]
            if product_code in inventario:
                code = force_message("Ingresa el codigo del producto nuevo ").strip().upper()
                name = force_message("Ingresa el nombre del producto nuevo: ")
                price = force_float("Ingresa el precio del producto nuevo: ")
                amount = force_int("Ingresa la cantidad que se tiene del producto nuevo")

                details["nombre"] = name
                details["precio"] = price
                details["cantidad"] = amount
                print("\nEl producto fue agregado correctamente")
                inventario[code] = details
            else:
                print("No existe un producto con ese codigo para ACTUALIZARLO")
    elif times == 0:
        print("No actualizaras ningun producto.")


""" ESTRUCTURA DEL PROGRAMA PRINCIPAL """
while True:
    op = menu()
    if op == 1:
        impresion_productos()
    if op == 2:
        consultar_producto()
    if op == 3:
        eliminar_producto()
    if op == 4:
        agregar_producto()
    if op == 5:
        actualizar_producto()
    elif op == 6:
        break
        exit()