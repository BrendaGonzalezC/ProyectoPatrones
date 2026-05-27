import socket

cliente = socket.socket()

cliente.connect(("localhost", 9999))

cliente.send("Inicio de sesión".encode())

respuesta = cliente.recv(1024).decode()

print(respuesta)

cliente.close()