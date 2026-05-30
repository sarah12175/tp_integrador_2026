from producto.producto import Producto

class Verdura(Producto):
    
    def __init__(self, codigo_barras, marca, nombre, precio_kg, stock, stock_minimo, tipo, peso_kg):
        #El precio que guardamos es precio_kg * peso_kg
        super().__init__(codigo_barras, marca, nombre, precio_kg * peso_kg, stock, stock_minimo)
        self.tipo = tipo       
        self.__precio_kg = precio_kg
        self.__peso_kg = peso_kg

    def calcular_precio(self):
        return round(self.__precio_kg * self.__peso_kg, 2)

    def mostrar_info(self):
        return (f"{self.tipo} {self.get_marca()}| {self.__peso_kg}kg x ${self.__precio_kg}/kg= ${self.calcular_precio()}| Stock:{self._stock}")
    