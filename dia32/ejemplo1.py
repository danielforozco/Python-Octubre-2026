# ejemplo grafica matplotlib

import matplotlib.pyplot as plt

# Datos de ejemplo
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

# Crear la figura y los ejes
plt.plot(x, y, marker='o', linestyle='-', color='b', label='Datos de ejemplo')

# Graficar los datos
plt.title("Ejemplo de Gráfica con Matplotlib")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")

# mostrar la gráfica
plt.show()