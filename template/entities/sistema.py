class Sistema:
    def __init__(self):
        self.productos = []
        self.estadios = []
        self.equipos = []
        self.fases = []
        self.partidos = []
        self.simulaciones = []

    def agregar_producto(self, producto):

        self.productos.append(producto)

    def agregar_partido(self, partido):

        self.partidos.append(partido)

    def agregar_simulacion(self, simulacion):

        self.simulaciones.append(simulacion)