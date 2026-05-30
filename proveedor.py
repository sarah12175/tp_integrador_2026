# pedido/proveedor.py

class Proveedor:

    def __init__(self, nombre, contacto):
        self.__nombre          = nombre
        self.__contacto        = contacto
        self.__pedidos_activos = []

    def recibir_pedido(self, pedido):
        self.__pedidos_activos.append(pedido)
        pedido.set_estado("confirmado")
        print(f"[PROVEEDOR {self.__nombre}] Pedido recibido:")
        print(f"→ {pedido.get_info()}")

    def confirmar_reabastecimiento(self, pedido, inventario):
        pedido.set_estado("entregado")
        inventario.actualizar_stock_tras_reposicion(pedido.get_nombre(), pedido.get_cantidad())
        print(f"[PROVEEDOR {self.__nombre}] Entrega confirmada:{pedido.get_nombre()} +{pedido.get_cantidad()} unidades")
        if pedido in self.__pedidos_activos:
            self.__pedidos_activos.remove(pedido)