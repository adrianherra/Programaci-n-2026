"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    NOMBRE: Adrián Herra Vargas
    FECHA: 07 Diciembre 2026
"""

import pandas as pd
from pathlib import Path
  
def cargar_datos(ruta):
    """Lee el CSV y devuelve el DataFrame."""
    try:
        ARCHIVO_CSV = Path(__file__).parent / ruta  #asignación de la ruta del archivo
        datos = pd.read_csv(ARCHIVO_CSV) #carga el archivo
        return datos # devuelve el Dataframe
    except FileNotFoundError:
        print(f"No encontramos el archivo: {ARCHIVO_CSV}")
        return None  # devuelve el None

def prospectos(ruta = "Leads.csv"):
    datos = cargar_datos(ruta)
    if datos is not None:
        filtro = ['Sede','Estado', 'Origen','Carrera','Fecha']
        datos = datos[filtro]
        return datos
    else:
        return None  


if __name__ == "__main__":
    prospectos = prospectos()
    if prospectos is not None:
        print("Datos: \n", prospectos.head())
 
    
  