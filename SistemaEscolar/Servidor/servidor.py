import socket

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Servidor iniciado...")

while True:
    cliente, direccion = server.accept()

    mensaje = cliente.recv(1024).decode()

    print("Mensaje recibido:", mensaje)

    cliente.send("Conexión exitosa".encode())

    cliente.close()