from producto.producto import Producto

class Cereal(Producto):
    
    def __init__(self, codigo_barras, marca, nombre, precio,stock, stock_minimo, sabor, peso_g):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.__sabor = sabor    
        self.__peso_g = peso_g   

    def mostrar_info(self):
        return (f"{self.get_marca()} {self.get_nombre()} ({self.__sabor}, {self.__peso_g}g) | Stock: {self._stock} | ${self.get_precio()}")