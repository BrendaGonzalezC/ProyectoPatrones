from Cliente.vista import Vista
from Cliente.controlador import Controlador

Vista.bienvenida()

if Controlador.login():
    Controlador.menu()# cambio prueba
