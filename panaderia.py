from producto.producto import Producto

class Panaderia(Producto):
    
    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo,tipo_pan, peso_kg, es_factura=False):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.__tipo_pan = tipo_pan
        self.__peso_kg = peso_kg
        self.__es_factura = es_factura

    def calcular_precio(self):
        return self.get_precio()

    def mostrar_info(self):
        if self.__es_factura:
            return (f"Factura {self.__tipo_pan} ({self.get_marca()})| ${self.get_precio()} c/u | Stock: {self._stock}")
        return (f"Pan {self.__tipo_pan} ({self.get_marca()}) | {self.__peso_kg}kg | ${self.get_precio()} | Stock: {self._stock}")