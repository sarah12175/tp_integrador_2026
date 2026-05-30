class Deposito:
    
    def __init__(self):
        self.__stock_reserva = {}

    def agregar_unidades(self, nombre, cantidad):
        if nombre in self.__stock_reserva:
            self.__stock_reserva[nombre] += cantidad
        else:
            self.__stock_reserva[nombre] = cantidad

    def consultar_reserva(self, nombre):
        return self.__stock_reserva.get(nombre, 0)

    def retirar_unidades(self, nombre, cantidad):

        if self.__stock_reserva.get(nombre, 0) >= cantidad:
            self.__stock_reserva[nombre] -= cantidad
            return True
        return False

    def get_stock_total(self):
        return self.__stock_reserva