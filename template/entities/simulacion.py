class Simulacion:
    contador_id = 1
    def __init__(self, estadio, producto, variabilidad):
        self.id = Simulacion.contador_id
        Simulacion.contador_id += 1
        self.estadio = estadio
        self.producto = producto
        self.variabilidad = variabilidad
        self.stock = 0
        self.ingresos = 0
        self.costos = 0
        self.eventos = []
        self.pedidos = []
        
    def agregar_evento(self, evento):
        self.eventos.append(evento)

    def agregar_pedido(self, pedido):
        self.pedidos.append(pedido)

    def __str__(self):
        return f"Simulación {self.id}"