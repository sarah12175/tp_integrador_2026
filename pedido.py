# pedido/pedido.py

class Pedido:
    def __init__(self, marca, nombre_producto, cantidad):
        self.__marca = marca
        self.__nombre_producto = nombre_producto
        self.__cantidad = cantidad
        self.__estado = "pendiente"   #pendiente/confirmado/entregado

    def get_info(self):
        return (f"Pedido: {self.__marca} {self.__nombre_producto} x{self.__cantidad} unidades | Estado: {self.__estado}")

    def get_cantidad(self):
        return self.__cantidad

    def get_marca(self):
        return self.__marca

    def get_nombre(self):
        return self.__nombre_producto

    def set_estado(self, estado):
        self.__estado = estado