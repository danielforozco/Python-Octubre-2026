from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# 1. Instanciamos la aplicación (nuestro Servidor Central)
app = FastAPI()

origins = [
    "http://127.0.0.1:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # Or ["*"] to allow all origins
    allow_credentials=True,     # Allow cookies and auth headers
    allow_methods=["*"],        # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],        # Allow all request headers
)

# 2. Usamos un 'Decorador' para definir la ruta.
# Le estamos diciendo a la aplicación: "Si alguien hace una petición GET
# a la ruta raíz ('/'), ejecuta inmediatamente la función que está debajo".
@app.get("/")
def enviar_saludo():
    # FastAPI convertirá automáticamente este diccionario de Python
    # en formato JSON (el formato estándar de intercambio en la web)
    return {"mensaje": "¡Hola Mundo! Tu primera API está oficialmente viva."}

# 3. Otra ruta diferente
@app.get("/estado")
def comprobar_estado():
    return {"status": "OK", "servidor": "Funcionando al 100%"}

# Definimos cómo DEBE verse un Libro al entrar a nuestro sistema
class LibroEntrada(BaseModel):
    titulo: str
    autor: str
    anio: int  # Si el usuario envía letras aquí, Pydantic lo rechazará automáticamente con un error HTTP 422.

# El decorador asume que es una ruta de creación (POST)
@app.post("/libros_registro")
def crear_libro(nuevo_libro: LibroEntrada):
    # Si el código llega a esta línea, tenemos GARANTÍA de validación.
    print(f"Guardando el libro {nuevo_libro.titulo} de {nuevo_libro.autor}")
    
    return {
        "estado": "Éxito",
        "libro_recibido": nuevo_libro
    }

@app.get("/usuarios/{usuario_id}")
def buscar_usuario(usuario_id: int):  # FastAPI convierte automáticamente el texto de la URL a un entero Python.
    return {
        "buscando": True,
        "id_objetivo": usuario_id
    }

libros_ficticios = [
    {"titulo": "1984", "autor": "Orwell"},
    {"titulo": "Dune", "autor": "Herbert"},
    {"titulo": "Rebelión en la granja", "autor": "Orwell"}
]

# Observa: El decorador es estático ('/buscar'), no tiene variables dentro {}.
@app.get("/buscar")
def filtrar_biblioteca(autor: str = None):  
    # Lo inicializamos = None para que sea opcional.
    
    if autor is None:
        return libros_ficticios  # Si no hay filtro en la URL, devolvemos todo.
        
    # Si nos pasaron un autor, hacemos un filtro rápido en la lista de python
    libros_filtrados = [l for l in libros_ficticios if l["autor"] == autor]
    
    return libros_filtrados