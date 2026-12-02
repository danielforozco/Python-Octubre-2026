# Cliente TCP simple que se conecta a un servidor y envía mensajes.
import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print(f"Conectado al servidor en {HOST}:{PORT}")

while True:
    mensaje = input("Ingrese su mensaje: ")
    client.send(mensaje.encode())

    if mensaje.lower() == "salir":
        print("Cerrando conexión...")
        break

    respuesta = client.recv(1024).decode()
    print(f"Respuesta del servidor: {respuesta}")

client.close()