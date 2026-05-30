from producto.producto import Producto

class Gaseosa(Producto):

    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo, litros):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.litros = litros

    def mostrar_info(self):
        return (f"{self.get_marca()} {self.get_nombre()} {self.litros}L| Stock: {self._stock} | ${self.get_precio()}")

    def aplicar_descuento_30(self): #aca asumo que la cantidad es 2 
        precio_2da = round(self.get_precio() * 0.70, 2)
        total = self.get_precio()+precio_2da 
        total = round(total, 2) 
        print(f"[Promo de 30% en la 2da unidad]= {self.get_marca()} {self.get_nombre()}:2 unid. → Total ${total}")
        return total

    def precio_promo(self): 
        precio_2da = round(self.get_precio() * 0.70, 2)
        total= self.get_precio()+precio_2da 
        total= round(total,2) 
        return total 
    
