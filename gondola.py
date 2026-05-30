from producto.galletita  import Galletita
from producto.gaseosa    import Gaseosa
from producto.perfumeria import Perfumeria
class Gondola:
    def __init__(self, nombre):
        self.__nombre= nombre #el nombre de la gondola indica el tipo de producto que ofrece  
        self.__productos= [] #lista de productos que hay en cada gondola 
        self.__sensor_activo = False

    def get_nombre(self):
        return self.__nombre

    def get_productos(self):
        return self.__productos 

    def agregar_producto(self, producto): #para agregar producto a la gondola 
        self.__productos.append(producto)
        self.__sensor_activo = True

    def quitar_producto(self, codigo): #para quitar producto de la gondola 
        for p in self.__productos:
            if p.get_codigo() == codigo:
                self.__productos.remove(p)
                if len(self.__productos) == 0:
                    self.__sensor_activo = False
                return True
        return False

    def sensor_detecta(self):
        return self.__sensor_activo

    def buscar_producto(self, codigo):
        for p in self.__productos:
            if p.get_codigo() == codigo:
                return p
        return None

    def mostrar_productos(self):
        print('='*50)
        print(f"GÓNDOLA: {self.get_nombre().upper()}")
        print('='*50)
        if len(self.get_productos())==0:
            print("Sin productos")
        else:
            for p in self.__productos:
                print(p.mostrar_info())

    def mostrar_promociones(self):
        print('='*50)
        print(f"PROMOCIONES en Gondola-{self.__nombre.upper()}")
        print('='*50)
        hay_promo = False
        for p in self.__productos:
            if isinstance(p, Galletita):
                p.aplicar_promo_2x1() #unicamente muestra el valor de la promo que ofrece 
                hay_promo = True
            elif isinstance(p, Gaseosa):
                p.aplicar_descuento_30() 
                hay_promo = True
            elif isinstance(p, Perfumeria):  
                p.aplicar_descuento_50()
                hay_promo = True
        if not hay_promo:
            print("Sin promociones en esta góndola") 

