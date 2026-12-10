from tqdm import tqdm
import time

nombres = ["Alice", "Bob", "Charlie", "David", "Eve"]

for nombre in tqdm(nombres, desc="Procesando"):
    print(f"\nNombre procesado: {nombre}")
    time.sleep(1)  # Simula un procesamiento que tarda 1 segundo