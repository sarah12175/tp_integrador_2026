# logica/carrito.py
from producto.galletita  import Galletita
from producto.gaseosa    import Gaseosa
from producto.perfumeria import Perfumeria

class Carrito:

    def __init__(self, almacen):
        self.__items = [] #lista de diccionario conformado por {producto, cantidad, precio_unitario, precio_final}
        self.__total   = 0.0
        self.__almacen = almacen

    def get_items(self):
        return self.__items 
    
    def get_almacen(self): 
        return self.__almacen 

    def escanear_codigo(self, codigo, cantidad=1):
        print(f"Escaneando código: {codigo}")
        producto = self.get_almacen().procesar_escaneo(codigo, cantidad)
        if producto is not None :
            precio_total = producto.get_precio() * cantidad
            self._agregar_item(producto, cantidad, precio_total)
        elif producto is None:
            print(f"ERROR: Producto con código {codigo} no disponible o stock insuficiente.")

    def _agregar_item(self, producto, cantidad, precio_final):
        self.get_items().append({"producto":producto, "cantidad":cantidad, "precio_final":precio_final})
        self.__total += precio_final
        self.actualizar_pantalla()

    def agregar_con_promo(self, producto, cantidad, precio_final):
        self._agregar_item(producto, cantidad, precio_final)

    def mostrar_total(self):
        return self.__total

    def actualizar_pantalla(self):
        print(f"Total actual: ${self.__total:.2f}")

    def mostrar_ticket(self):
        print('='*55)
        print("TICKET DE COMPRA")
        print('='*55)
    
        for fila in self.__items:
            producto = fila["producto"]
            cantidad = fila["cantidad"]
            print(f"-{producto.get_marca()} {producto.get_nombre()} x{cantidad}: ${fila['precio_final']:.2f}")
    
        print(f"\nTOTAL SIN PROMOCIONES: ${self.__total:.2f}")
        print('─'*55)
        print("Aplicando promociones...")
    
        ahorro = 0
    
        for fila in self.__items:
            producto = fila["producto"]
            cantidad = fila["cantidad"]
        
            if isinstance(producto, Galletita):
                num_pares   = cantidad // 2
                num_impares = cantidad % 2
                for i in range(num_pares):
                    ahorro += producto.get_precio()
                    print(f"2x1 {producto.get_nombre()}: -${producto.get_precio()}")
                if num_impares == 1:
                    print(f"{producto.get_nombre()}x1 sin promo: ${producto.get_precio()}")
        
            elif isinstance(producto, Gaseosa):
                if cantidad >= 2:
                    num_pares   = cantidad // 2
                    num_impares = cantidad % 2
                    for i in range(num_pares):
                        descuento = round(producto.get_precio() * 0.30, 2)
                        ahorro += descuento
                        print(f"-30% 2da {producto.get_nombre()}: -${descuento}")
        
            elif isinstance(producto, Perfumeria):
                descuento = round(producto.get_precio() * 0.50 * cantidad, 2)
                ahorro += descuento
                print(f"-50% {producto.get_nombre()}: -${descuento}")
    
            total_final = self.__total - ahorro
        print('─'*55)
        print(f"AHORRO TOTAL: ${ahorro:.2f}")
        print(f"TOTAL FINAL:  ${total_final:.2f}")
        print('='*55)