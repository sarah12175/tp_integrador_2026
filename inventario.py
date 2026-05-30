# control/inventario.py
from control.deposito  import Deposito
from pedido.pedido     import Pedido
from pedido.proveedor  import Proveedor

class Inventario:

    def __init__(self, umbral_global=10):
        self.__registro      = {}
        self.__deposito      = Deposito()
        self.__umbral_global = umbral_global
        self.__proveedor     = Proveedor("Distribuidor", "Contacto")

    def registrar_producto(self, producto):
        self.__registro[producto.get_nombre()] = producto
        self.__deposito.agregar_unidades(producto.get_nombre(), 50)

    def monitorear_stock(self, producto):
        nombre         = producto.get_nombre()
        stock_gondola  = producto.get_stock()
        stock_deposito = self.__deposito.consultar_reserva(nombre)

        if stock_gondola == 0:
            if self.reponer_desde_deposito(producto):
                stock_gondola  = producto.get_stock()
                stock_deposito = self.__deposito.consultar_reserva(nombre)

        if self.verificar_minimo(producto):
            print(f"Stock de góndola de '{nombre}' tiene actualmente ({stock_gondola}) y está por debajo de su mínimo ({producto.get_stock_minimo()}). Buscando en depósito...")
            if self.reponer_desde_deposito(producto):
                stock_gondola  = producto.get_stock()
                stock_deposito = self.__deposito.consultar_reserva(nombre)

        stock_total = stock_gondola + stock_deposito #si el stock total(góndola+depósito)esta por debajo del umbral global, hay que generar pedido al proveedor externo
        if stock_total < self.__umbral_global:
            pedido = self.generar_pedido(producto)
            self.__proveedor.recibir_pedido(pedido)
            self.__proveedor.confirmar_reabastecimiento(pedido, self)

    def verificar_minimo(self, producto):
        return producto.necesita_reposicion()

    def reponer_desde_deposito(self, producto):
        nombre    = producto.get_nombre()
        a_reponer = 20
        if self.__deposito.retirar_unidades(nombre, a_reponer):
            producto.incrementar_stock(a_reponer)
            print(f"[DEPÓSITO] Reposición interna: +{a_reponer} unidades de {nombre}→ góndola")
            return True
        print(f"[DEPÓSITO] Sin reserva suficiente para {nombre}")
        return False

    def generar_pedido(self, producto):
        cantidad_pedir = 100
        pedido = Pedido(producto.get_marca(), producto.get_nombre(), cantidad_pedir)
        print(f"[INVENTARIO]Stock crítico de '{producto.get_nombre()}'(góndola: {producto.get_stock()}, mínimo producto: {producto.get_stock_minimo()}). Generando pedido al proveedor...")
        return pedido

    def actualizar_stock_tras_reposicion(self, nombre_producto, cantidad):
        if nombre_producto in self.__registro:
            stock_gondola  = cantidad // 2
            stock_deposito = cantidad - stock_gondola #la otra mitad 
            self.__registro[nombre_producto].incrementar_stock(stock_gondola)
            self.__deposito.agregar_unidades(nombre_producto, stock_deposito)
            print(f"[INVENTARIO]Stock actualizado: {nombre_producto}+{stock_gondola} en góndola, +{stock_deposito} en depósito")
