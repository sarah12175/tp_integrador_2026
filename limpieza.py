from producto.producto import Producto

class Limpieza(Producto):
    
    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo, tipo_l, contenido):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.__tipo_l = tipo_l      
        self.__contenido = contenido   

    def mostrar_info(self):
        return (f"{self.get_marca()} {self.get_nombre()} ({self.__tipo_l}, {self.__contenido})| Stock: {self._stock} | ${self.get_precio()}")