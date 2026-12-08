"""
PROYECTO · PARTE 2 — analisis.py: 
Adrián Herra Vargas

"""


from datos import cargar_datos

datos = cargar_datos()   

if datos is not None:
    print(datos.head())
