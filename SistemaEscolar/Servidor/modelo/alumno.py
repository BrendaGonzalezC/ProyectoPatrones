class Alumno:
    def __init__(self, matricula, nombre):
        self.matricula = matricula
        self.nombre = nombre

    def mostrar(self):
        return f"{self.matricula} - {self.nombre}"