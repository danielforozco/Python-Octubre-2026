import pandas as pd

# - Carga csv adjunto con pandas y muéstralo por pantalla.
# - Guarda el csv como un xlsx.

df = pd.read_csv('personas.csv')
print(df)

df.to_excel('personas.xlsx', index=False)

# - Carga xlsx adjunto con pandas y muéstralo por pantalla.
# - Guarda el xlsx como un csv.

df = pd.read_excel('productos.xlsx')
print(df)  

df.to_csv('productos.csv', index=False)

