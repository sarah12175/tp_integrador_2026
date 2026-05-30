# menu.py
import os
from logica.tablet  import Tablet
from producto.galletita  import Galletita
from producto.gaseosa    import Gaseosa
from producto.perfumeria import Perfumeria

def continuar():
    input("\nPresioná Enter para continuar...")
    
#MENÚ PRINCIPAL
def menu_principal(almacen, carrito):
    while True:
        print("\n=== BIENVENIDO AL SUPERMERCADO ===")
        print("1. Ver góndolas")
        print("2. Ver carrito")
        print("3. Pagar")
        print("4. Salir")

        opcion = input("\nElegí una opción: ")

        if opcion == "1":
            menu_gondolas(almacen, carrito)
        elif opcion == "2":
            menu_carrito(carrito)
        elif opcion == "3":
            items = carrito.get_items()
            if len(items) == 0:
                print("\nEl carrito está vacío!")
                continuar()
            else:
                carrito.mostrar_ticket()
                print("\n¡Pago realizado! Gracias por su compra.")
                continuar()
                break
        elif opcion == "4":
            print("\nHasta luego!")
            break
        else:
            print("\nOpción inválida, intentá de nuevo.")
            continuar()

#MENÚ GÓNDOLAS
def menu_gondolas(almacen, carrito):
    gondolas = almacen.get_gondolas()

    while True:
        print("\n=== GÓNDOLAS DISPONIBLES ===")
        for i, gondola in enumerate(gondolas):
            print(f"{i+1}. {gondola.get_nombre()}")
        print(f"{len(gondolas)+1}. Volver")

        opcion = input("\nElegí una góndola: ")

        if opcion == str(len(gondolas) + 1):
            break
        elif opcion.isdigit() and 1 <= int(opcion) <= len(gondolas):
            menu_gondola_individual(almacen, carrito, gondolas[int(opcion) - 1])
        else:
            print("\nOpción inválida, intentá de nuevo.")

#MENÚ GÓNDOLA INDIVIDUAL
def menu_gondola_individual(almacen, carrito, gondola):
    while True:
        print(f"\n=== {gondola.get_nombre().upper()} ===")
        print("1. Ver productos")
        print("2. Ver promociones")
        print("3. Agregar producto al carrito")
        print("4. Volver")

        opcion = input("\nElegí una opción: ")

        if opcion == "1":
            gondola.mostrar_productos()
            continuar()
        elif opcion == "2":
            gondola.mostrar_promociones()
            continuar()
        elif opcion == "3":
            agregar_producto(almacen, carrito, gondola)
        elif opcion == "4":
            break
        else:
            print("\nOpción inválida, intentá de nuevo.")

#AGREGAR PRODUCTO 
def agregar_producto(almacen, carrito, gondola):
    productos = gondola.get_productos()
    print(f"PRODUCTOS EN {gondola.get_nombre().upper()}")
    for i, p in enumerate(productos):
        print(f"{i+1}. {p.get_marca()} {p.get_nombre()} - ${p.get_precio()} (stock: {p.get_stock()})")

    opcion = input("Elegí un producto (o 0 para volver):")
    if opcion == "0":
        return
    elif not (opcion.isdigit() and 1 <= int(opcion) <= len(productos)):
        print("\nOpción inválida.")
        return

    producto = productos[int(opcion) - 1]
    try:
        cantidad = int(input(f"\n¿Cuántas unidades de '{producto.get_nombre()}' querés? "))
        if cantidad <= 0:
            print("La cantidad debe ser mayor a 0.")
            return
    except ValueError:
        print("Cantidad inválida.")
        return

    if producto.get_stock() < cantidad:
        print(f"\nStock insuficiente. Hay {producto.get_stock()} unidades disponibles.")
        return

    tiene_promo = almacen.tiene_promo(producto)

    # Gaseosa:la promo solo aplica si el usuario lleva 2 o mas
    if isinstance(producto, Gaseosa) and cantidad < 2:
        tiene_promo = False

    # Galletita:el 2x1 solo aplica si llevan 2 o mas
    if isinstance(producto, Galletita) and cantidad < 2:
        tiene_promo = False

    if tiene_promo:
        precio_sin_promo = producto.get_precio() * cantidad
        precio_con_promo = almacen.calcular_promocion(producto, cantidad)

        print(f"¡PROMO disponible!")
        print(f"Sin promo:  ${precio_sin_promo:.2f}")
        print(f"Con promo:  ${precio_con_promo:.2f}")
        usar_promo = input("¿Aplicar promoción? (s/n): ").strip().lower()

        if usar_promo == "s":
            if isinstance(producto, Galletita):
                unidades_a_descontar = cantidad 

            producto.decrementar_stock(unidades_a_descontar)
            almacen._Almacen__inventario.monitorear_stock(producto)
            carrito.agregar_con_promo(producto, cantidad, precio_con_promo)

            if isinstance(producto, Galletita):
                print(f" {producto.get_nombre()} x{cantidad} agregado con PROMO 2x1!")
            else:
                print(f"{producto.get_nombre()} x{cantidad} agregado con PROMO!")
            continuar()
            return

    carrito.escanear_codigo(producto.get_codigo(), cantidad)
    print(f"{producto.get_nombre()} x{cantidad} agregado al carrito!")
    continuar()

#MENÚ CARRITO
def menu_carrito(carrito):
    items = carrito.get_items()

    if len(items) == 0:
        print("TU CARRITO")
        print("El carrito está vacío.")
        continuar()
        return

    while True:
        print("TU CARRITO")
        for i, item in enumerate(items):
            p = item["producto"]
            print(f"{i+1}. {p.get_marca()} {p.get_nombre()} "
                  f"x{item['cantidad']} → ${item['precio_final']:.2f}")
        print(f"Total acumulado: ${carrito.mostrar_total():.2f}")
        print("1. Volver")

        opcion = input("Elegí una opción: ")
        if opcion == "1":
            break
        else:
            print("Opción inválida.")
