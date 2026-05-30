# main.py
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from control.almacen import Almacen
from logica.gondola  import Gondola
from logica.carrito  import Carrito
from menu            import menu_principal

def main():
    almacen = Almacen()

    #Galletas 
    g_galletas = Gondola("Galletas")
    almacen.agregar_gondola(g_galletas)
    prod1  = almacen.especializar_producto("galletita", "G001", "Oreo",      "Clasica",    650,  80, 15, sabor="chocolate", peso_g=118)
    prod2  = almacen.especializar_producto("galletita", "G002", "Terrabusi", "Merengada",  420,  60, 15, sabor="vainilla",  peso_g=150)
    prod3  = almacen.especializar_producto("galletita", "G003", "Mahon",     "Integrales", 380,   3, 15, sabor="integral",  peso_g=200)
    almacen.registrar_producto(prod1, g_galletas)
    almacen.registrar_producto(prod2, g_galletas)
    almacen.registrar_producto(prod3, g_galletas)

    #Gaseosas 
    g_gaseosas = Gondola("Gaseosas")
    almacen.agregar_gondola(g_gaseosas)
    prod4  = almacen.especializar_producto("gaseosa", "GA001", "Pepsi",      "Cola",       1800, 40, 10, litros=1.5)
    prod5  = almacen.especializar_producto("gaseosa", "GA002", "7Up",        "Lima Limon", 1600, 35, 10, litros=1.5)
    prod6  = almacen.especializar_producto("gaseosa", "GA003", "Cunnington", "Naranja",     900,  2, 10, litros=2.25)
    almacen.registrar_producto(prod4, g_gaseosas)
    almacen.registrar_producto(prod5, g_gaseosas)
    almacen.registrar_producto(prod6, g_gaseosas)

    #Perfumería
    g_perfumeria = Gondola("Perfumeria")
    almacen.agregar_gondola(g_perfumeria)
    prod7  = almacen.especializar_producto("perfumeria", "P001", "Dove",   "Shampoo Hidratante",  1200, 50, 10, tipo_p="liquido", contenido="400ml")
    prod8  = almacen.especializar_producto("perfumeria", "P002", "Skip",   "Jabon en polvo",      1500, 30, 10, tipo_p="polvo",   contenido="800g")
    prod9  = almacen.especializar_producto("perfumeria", "P003", "Rexona", "Desodorante Roll-On",  800, 25, 10, tipo_p="solido",  contenido="50ml")
    almacen.registrar_producto(prod7, g_perfumeria)
    almacen.registrar_producto(prod8, g_perfumeria)
    almacen.registrar_producto(prod9, g_perfumeria)

    #Verdulería 
    g_verduleria = Gondola("Verduleria")
    almacen.agregar_gondola(g_verduleria)
    prod10 = almacen.especializar_producto("verdura", "V001", "Local", "Tomate Perita",    300, 20, 5, tipo_v="tomate",    peso_kg=0.5)
    prod11 = almacen.especializar_producto("verdura", "V002", "Local", "Lechuga Mantecosa",150, 15, 5, tipo_v="lechuga",   peso_kg=0.3)
    prod12 = almacen.especializar_producto("verdura", "V003", "Local", "Zanahoria",        200, 18, 5, tipo_v="zanahoria", peso_kg=1.0)
    almacen.registrar_producto(prod10, g_verduleria)
    almacen.registrar_producto(prod11, g_verduleria)
    almacen.registrar_producto(prod12, g_verduleria)

    #Carnicería
    g_carniceria = Gondola("Carniceria")
    almacen.agregar_gondola(g_carniceria)
    prod13 = almacen.especializar_producto("carne", "C001", "Frigorifico Don Juan", "Asado",   2800, 10, 3, tipo_corte="Asado",  peso_kg=1.2, es_embutido=False)
    prod14 = almacen.especializar_producto("carne", "C002", "Frigorifico Don Juan", "Lomo",    4500,  8, 3, tipo_corte="Lomo",   peso_kg=0.8, es_embutido=False)
    prod15 = almacen.especializar_producto("carne", "C003", "La Salamandra",        "Chorizo",  350, 30, 5, tipo_corte="Chorizo",peso_kg=0,   es_embutido=True)
    almacen.registrar_producto(prod13, g_carniceria)
    almacen.registrar_producto(prod14, g_carniceria)
    almacen.registrar_producto(prod15, g_carniceria)

    #Panadería
    g_panaderia = Gondola("Panaderia")
    almacen.agregar_gondola(g_panaderia)
    prod16 = almacen.especializar_producto("panaderia", "PA001", "El Trigo", "Pan Frances",  180, 20,  5, tipo_pan="Frances",  peso_kg=0.05, es_factura=False)
    prod17 = almacen.especializar_producto("panaderia", "PA002", "El Trigo", "Pan Lactal",   550, 15,  5, tipo_pan="Lactal",  peso_kg=0.5,  es_factura=False)
    prod18 = almacen.especializar_producto("panaderia", "PA003", "El Trigo", "Medialuna",    120, 40, 10, tipo_pan="Medialuna", peso_kg=0.08, es_factura=True)
    almacen.registrar_producto(prod16, g_panaderia)
    almacen.registrar_producto(prod17, g_panaderia)
    almacen.registrar_producto(prod18, g_panaderia)

    #Limpieza
    g_limpieza = Gondola("Limpieza del Hogar")
    almacen.agregar_gondola(g_limpieza)
    prod19 = almacen.especializar_producto("limpieza", "L001", "Mr Musculo", "Limpiavidrios",  900, 20, 5, tipo_l="spray",   contenido="500ml")
    prod20 = almacen.especializar_producto("limpieza", "L002", "Cif",        "Crema Multiuso", 750, 25, 5, tipo_l="crema",   contenido="500g")
    prod21 = almacen.especializar_producto("limpieza", "L003", "Vim",        "Lavandina",      600, 30, 5, tipo_l="liquido", contenido="1L")
    almacen.registrar_producto(prod19, g_limpieza)
    almacen.registrar_producto(prod20, g_limpieza)
    almacen.registrar_producto(prod21, g_limpieza)

    #Cereales
    g_cereales = Gondola("Cereales y Desayuno")
    almacen.agregar_gondola(g_cereales)
    prod22 = almacen.especializar_producto("cereal", "CE001", "Kelloggs", "Froot Loops",       1200, 15, 5, sabor="frutal",    peso_g=300)
    prod23 = almacen.especializar_producto("cereal", "CE002", "Quaker",   "Avena Instantanea",  650, 20, 5, sabor="neutro",    peso_g=500)
    prod24 = almacen.especializar_producto("cereal", "CE003", "Nestle",   "Nesquik Cereal",     980, 12, 5, sabor="chocolate", peso_g=300)
    almacen.registrar_producto(prod22, g_cereales)
    almacen.registrar_producto(prod23, g_cereales)
    almacen.registrar_producto(prod24, g_cereales)

    #Carrito y menu 
    carrito = Carrito(almacen)
    menu_principal(almacen, carrito)


main()
