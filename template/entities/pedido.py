from abc import ABC, abstractmethod
class Pedido(ABC):

    def __init__(self, producto, cantidad_lotes, fecha_pedido):

        self.producto = producto
        self.cantidad_lotes = cantidad_lotes
        self.fecha_pedido = fecha_pedido

    @abstractmethod
    def calcular_costo(self):
        pass