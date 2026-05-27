from Servidor.datos.database import db
from Servidor.modelo.materia import Materia

class MateriaService:

    @staticmethod
    def agregar_materia(clave, nombre):
        materia = Materia(clave, nombre)
        db.materias.append(materia)

    @staticmethod
    def mostrar_materias():
        for materia in db.materias:
            print(materia.mostrar())