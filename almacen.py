from control.inventario  import Inventario
from logica.gondola      import Gondola
from logica.tablet       import Tablet
from producto.galletita  import Galletita
from producto.gaseosa    import Gaseosa
from producto.perfumeria import Perfumeria
from producto.verduleria import Verdura
from producto.carniceria import Carne
from producto.panaderia  import Panaderia
from producto.limpieza   import Limpieza
from producto.cereal     import Cereal

class Almacen:

    def __init__(self):
        self.__catalogo   = {}
        self.__gondolas   = []
        self.__inventario = Inventario(umbral_global=10)

    def get_gondolas(self):
        return list(self.__gondolas)

    def registrar_producto(self, producto, gondola):
        self.__catalogo[producto.get_codigo()] = producto
        gondola.agregar_producto(producto)
        self.__inventario.registrar_producto(producto)

    def agregar_gondola(self, gondola):
        self.__gondolas.append(gondola)

    def determinar_precio(self, codigo):
        producto = self.__catalogo.get(codigo)
        if producto:
            return producto.get_precio()
        return None

    def calcular_promocion(self, producto, cantidad=1):
        if isinstance(producto, Galletita):
            if cantidad >= 2:
                num_pares   = cantidad // 2
                num_impares = cantidad % 2
                return num_pares * producto.get_precio() + num_impares * producto.get_precio()
        elif isinstance(producto, Gaseosa):
            if cantidad >= 2:
                num_pares   = cantidad // 2
                num_impares = cantidad % 2
                precio_par  = producto.aplicar_descuento_30()  
                return round(num_pares * precio_par + num_impares * producto.get_precio(), 2)
            return producto.get_precio() * cantidad

        elif isinstance(producto, Perfumeria):
            precio_unit = producto.aplicar_descuento_50()
            return round(precio_unit * cantidad, 2)

        else:
            return producto.get_precio() * cantidad

    def tiene_promo(self, producto):
        return isinstance(producto, (Galletita, Gaseosa, Perfumeria))

    def chequear_disponibilidad(self, codigo, cantidad):
        producto = self.__catalogo.get(codigo)
        if producto is not None: 
            if producto.get_stock() >= cantidad: 
                return True 
            return False 
        return False 

    def procesar_escaneo(self, codigo, cantidad):
        if not self.chequear_disponibilidad(codigo, cantidad):
            return None
        producto = self.__catalogo[codigo]
        producto.decrementar_stock(cantidad)
        self.__inventario.monitorear_stock(producto)
        return producto
    def especializar_producto(self, tipo, codigo, marca, nombre, precio, stock, stock_minimo,
                          sabor=None, peso_g=None, litros=None, tipo_p=None,
                          contenido=None, tipo_v=None, peso_kg=None, tipo_corte=None,
                          es_embutido=False, tipo_pan=None, es_factura=False,
                          tipo_l=None):

        if tipo == "galletita":
            return Galletita(codigo, marca, nombre, precio, stock, stock_minimo, sabor, peso_g)
        elif tipo == "gaseosa":
            return Gaseosa(codigo, marca, nombre, precio, stock, stock_minimo, litros)
        elif tipo == "perfumeria":
            return Perfumeria(codigo, marca, nombre, precio, stock, stock_minimo, tipo_p, contenido)
        elif tipo == "verdura":
            return Verdura(codigo, marca, nombre, precio, stock, stock_minimo, tipo_v, peso_kg)
        elif tipo == "carne":
            return Carne(codigo, marca, nombre, precio, stock, stock_minimo, tipo_corte, peso_kg, es_embutido)
        elif tipo == "panaderia":
            return Panaderia(codigo, marca, nombre, precio, stock, stock_minimo, tipo_pan, peso_kg, es_factura)
        elif tipo == "limpieza":
            return Limpieza(codigo, marca, nombre, precio, stock, stock_minimo, tipo_l, contenido)
        elif tipo == "cereal":
            return Cereal(codigo, marca, nombre, precio, stock, stock_minimo, sabor, peso_g)
        else:
            raise ValueError(f"Tipo de producto desconocido: {tipo}")
    
    def mostrar_supermercado(self):
        print('='*55)
        print("  BIENVENIDOS AL SUPERMERCADO")
        print('='*55)
        for g in self.__gondolas:
            tablet = Tablet(g)
            tablet.mostrar_vista_productos()
