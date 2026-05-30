from producto.producto import Producto

class Perfumeria(Producto):

    def __init__(self, codigo_barras, marca, nombre, precio, stock, stock_minimo, tipo_p, contenido):
        super().__init__(codigo_barras, marca, nombre, precio, stock, stock_minimo)
        self.tipo_p = tipo_p
        self.contenido = contenido

    def mostrar_info(self):
        return (f"{self.get_marca()} {self.get_nombre()} ({self.contenido}) | Stock: {self._stock} | ${self.get_precio()}")

    def aplicar_descuento_50(self):
        precio_final = round(self.get_precio() * 0.50, 2)
        print(f"[Promo de 50% en precio original]= {self.get_marca()} {self.get_nombre()}:antes ${self.get_precio()} → ahora ${precio_final}")
        return precio_final

    def precio_promo(self):
        return round(self.get_precio() * 0.50, 2)
