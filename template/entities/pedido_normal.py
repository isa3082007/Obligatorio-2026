from entities.pedido import Pedido
class PedidoNormal(Pedido):
    def calcular_costo(self):
        return self.cantidad_lotes * self.producto.costo_lote