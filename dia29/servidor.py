# Servidor TCP simple que escucha en un puerto específico y responde a los mensajes recibidos.
import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Servidor escuchando en {HOST}:{PORT}")

conn, addr = server.accept()
print(f"Conexión establecida desde {addr}")

while True:
    mensaje = conn.recv(1024).decode()
    
    if not mensaje or mensaje.lower() == "salir":
        print("Cerrando conexión...")
        break

    print(f"Mensaje recibido: {mensaje}")

    respuesta = input("Ingrese su respuesta: ")
    conn.send(respuesta.encode())

conn.close() 
server.close()