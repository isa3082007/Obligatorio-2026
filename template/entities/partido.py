class Partido:
    def __init__(self,equipo1,equipo2,fecha,estadio,fase):
        self.equipo1 = equipo1
        self.equipo2 = equipo2
        self.fecha = fecha
        self.estadio = estadio
        self.fase = fase

    def __str__(self):
        return f"{self.equipo1} vs {self.equipo2}"