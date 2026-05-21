from entities.pedido import Pedido
class PedidoUrgente(Pedido):
    def calcular_costo(self):
        costo_base = self.cantidad_lotes * self.producto.costo_lote
        return costo_base * 1.30