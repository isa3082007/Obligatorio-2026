class Fase:
    def __init__(self, nombre, factor_asistencia):
        self.nombre = nombre
        self.factor_asistencia = factor_asistencia

    def __str__(self):
        return self.nombre