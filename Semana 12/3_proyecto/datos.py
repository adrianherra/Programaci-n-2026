"""PROYECTO · PARTE 1 (GUIADA) — datos.py: cargar y preparar
Este módulo SOLO lee y prepara datos. No usa menú ni input.

  cargar_datos(ruta)
      Con try/except: devuelve el DataFrame del archivo.
      Si el archivo no existe (FileNotFoundError), muestra un mensaje y devuelve None.

  agregar_saldo(datos)
      Devuelve una COPIA de datos con la columna "Saldo" (nacimientos - defunciones).
      La tabla original no debe cambiar.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe ambas funciones.

Compruebe: python verificar.py datos
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path
  
def cargar_datos(ruta = "nacimientos_defunciones.csv"):
    """Lee el CSV y devuelve el DataFrame."""
    try:
        ARCHIVO_CSV = Path(__file__).parent / ruta  #asignación de la ruta del archivo
        datos = pd.read_csv(ARCHIVO_CSV) #carga el archivo
        return datos # devuelve el Dataframe
    except FileNotFoundError:
        print(f"No encontramos el archivo: {ARCHIVO_CSV}")
        return None  # devuelve el None

def agregar_saldo(datos):
    """Funcion para agregar la columna Saldo al Dataframe datos"""
    datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]    
    return datos #devuelve el dataframe con la columna Saldo

if __name__ == "__main__":
    datos = cargar_datos()
    datos = agregar_saldo(datos)
    if datos is not None:
        print("Datos: \n", datos.head())
 

