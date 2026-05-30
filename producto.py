#clase padre 
class Producto:
    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo):
        self.__codigo_barras = codigo_barras
        self.__marca = marca
        self.__nombre = nombre
        self.__precio = precio
        self._stock = stock
        self._stock_minimo = stock_minimo

    def get_codigo(self):
        return self.__codigo_barras

    def get_marca(self):
        return self.__marca

    def get_nombre(self):
        return self.__nombre

    def get_precio(self):
        return self.__precio

    def get_stock(self):
        return self._stock

    def get_stock_minimo(self):
        return self._stock_minimo

    def decrementar_stock(self, cantidad):
        if self._stock >= cantidad:
            self._stock -= cantidad
            return True
        return False
    
    def incrementar_stock(self, cantidad):
        self._stock += cantidad

    def necesita_reposicion(self):
        if self._stock < self._stock_minimo:
            return True
        return False
