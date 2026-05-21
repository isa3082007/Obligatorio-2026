class Equipo:
    def __init__(self, nombre, codigo_fifa, factor_asistencia):

        self.nombre = nombre
        self.codigo_fifa = codigo_fifa
        self.factor_asistencia = factor_asistencia

    def __str__(self):
        return self.nombre