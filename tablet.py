class Tablet:
   
    def __init__(self, gondola):
        self.__gondola_asociada = gondola

    def mostrar_vista_productos(self):
        self.__gondola_asociada.mostrar_productos()

    def mostrar_vista_promociones(self):
        self.__gondola_asociada.mostrar_promociones()
