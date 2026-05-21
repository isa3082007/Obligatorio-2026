class Producto:
    def __init__(self, nombre, precio, lote, costo_lote, tasa_consumo):
        self.nombre = nombre
        self.precio = precio
        self.lote = lote
        self.costo_lote = costo_lote
        self.tasa_consumo = tasa_consumo

    def __str__(self):

        return f"{self.nombre}, USD {self.precio}"

