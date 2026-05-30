from producto.producto import Producto

class Carne(Producto):
    def __init__(self, codigo_barras, marca, nombre, precio_kg,stock, stock_minimo, tipo_corte, peso_kg, es_embutido=False):
        if es_embutido:
            precio_final = precio_kg
        else:
            precio_final = round(precio_kg * peso_kg, 2)
        super().__init__(codigo_barras, marca, nombre, precio_final, stock, stock_minimo)
        self.__tipo_corte = tipo_corte
        self.__precio_kg = precio_kg
        self.__peso_kg  = peso_kg
        self.__es_embutido = es_embutido

    def calcular_precio(self):
        return self.get_precio()
    
    def mostrar_info(self):
        if self.__es_embutido:
            return (f"{self.get_nombre()} ({self.get_marca()}) | Precio por unidad: ${self.get_precio()} | Stock: {self._stock}")
        return (f"{self.__tipo_corte} ({self.get_marca()}) | {self.__peso_kg}kg x ${self.__precio_kg}/kg = ${self.calcular_precio()} | Stock: {self._stock}")