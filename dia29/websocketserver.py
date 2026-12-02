import asyncio
import websockets

clientes = set()

async def handler(websocket):
    clientes.add(websocket)
    print(f"Cliente conectado: {websocket.remote_address}")

    try:
        async for message in websocket:
            print(f"Mensaje recibido: {message}")

            # Enviar el mensaje a todos los clientes conectados
            for cliente in clientes:
                try:
                    await cliente.send(f"Servidor recibió: {message}")
                except websockets.exceptions.ConnectionClosed:
                    clientes.discard(cliente)
                    print(f"Cliente desconectado: {cliente.remote_address}")

    except websockets.ConnectionClosed:
        print(f"Cliente desconectado: {websocket.remote_address}")
    finally:
        clientes.discard(websocket)

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Servidor WebSocket iniciado en ws://localhost:8765")
        await asyncio.Future()  # Mantener el servidor en ejecución 

asyncio.run(main())             