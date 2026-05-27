from Servidor.datos.database import db
from Servidor.modelo.alumno import Alumno

class AlumnoService:

    @staticmethod
    def agregar_alumno(matricula, nombre):
        alumno = Alumno(matricula, nombre)
        db.alumnos.append(alumno)

    @staticmethod
    def mostrar_alumnos():
        for alumno in db.alumnos:
            print(alumno.mostrar())