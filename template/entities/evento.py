class Evento:
    def __init__(self, partido):
        self.partido = partido
        self.asistencia_real = 0
        self.demanda = 0
        self.ventas = 0

    def __str__(self):
        return str(self.partido)