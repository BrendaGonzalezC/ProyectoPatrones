class Materia:
    def __init__(self, clave, nombre):
        self.clave = clave
        self.nombre = nombre

    def mostrar(self):
        return f"{self.clave} - {self.nombre}"