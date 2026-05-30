from producto.producto import Producto

class Galletita(Producto):

    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo, sabor, peso_g):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.sabor = sabor
        self.peso_g = peso_g

    def mostrar_info(self):
        return (f"{self.get_marca()} {self.get_nombre()} {self.sabor}, {self.peso_g}g | Stock: {self._stock} | ${self.get_precio()}")

    def aplicar_promo_2x1(self):
        precio_final = self.get_precio()
        print(f"[Promo 2x1 en galletita]= {self.get_marca()} {self.get_nombre()}: paga ${precio_final} y lleva 2 unidades")
        return precio_final

    def precio_promo(self):
        return self.get_precio() 
