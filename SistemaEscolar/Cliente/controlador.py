from Servidor.logica.auth import Auth
from Servidor.logica.alumnos_service import AlumnoService
from Servidor.logica.materias_service import MateriaService

class Controlador:

    @staticmethod
    def login():
        usuario = input("Usuario: ")
        password = input("Password: ")

        if Auth.login(usuario, password):
            print("Acceso correcto")
            return True
        else:
            print("Acceso denegado")
            return False

    @staticmethod
    def menu():
        while True:

            print("\n--- SISTEMA ESCOLAR ---")
            print("1. Agregar alumno")
            print("2. Mostrar alumnos")
            print("3. Agregar materia")
            print("4. Mostrar materias")
            print("5. Reporte")
            print("6. Salir")

            opcion = input("Opción: ")

            if opcion == "1":
                matricula = input("Matrícula: ")
                nombre = input("Nombre: ")
                AlumnoService.agregar_alumno(matricula, nombre)

            elif opcion == "2":
                AlumnoService.mostrar_alumnos()

            elif opcion == "3":
                clave = input("Clave: ")
                nombre = input("Nombre materia: ")
                MateriaService.agregar_materia(clave, nombre)

            elif opcion == "4":
                MateriaService.mostrar_materias()

            elif opcion == "5":
                print("\n--- REPORTE GENERAL ---")
                AlumnoService.mostrar_alumnos()
                MateriaService.mostrar_materias()

            elif opcion == "6":
                break