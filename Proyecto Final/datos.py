"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    NOMBRE: Adrián Herra Vargas
    FECHA: 07 Diciembre 2026
"""

import pandas as pd
import numpy as np
from pathlib import Path
  
def cargar_datos(ruta = "Leads.csv"):
    """Lee el CSV y devuelve el DataFrame."""
    try:
        ARCHIVO_CSV = Path(__file__).parent / ruta  #asignación de la ruta del archivo
        datos = pd.read_csv(ARCHIVO_CSV) #carga el archivo
        return datos # devuelve el Dataframe
    except FileNotFoundError:
        print(f"No encontramos el archivo: {ARCHIVO_CSV}")
        return None  # devuelve el None

if __name__ == "__main__":
    datos = cargar_datos()
    if datos is not None:
        print("Datos: \n", datos.head())
 

