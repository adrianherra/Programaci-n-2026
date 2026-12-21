"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    
    Nombre: Adrián Herra Vargas
    Archivo: datos.py
    Versión: 1.0
""" 
from pathlib import Path
import pandas as pd
 
RUTA = Path(__file__).parent / "Leads.csv"

"""
    Funcion para cargar y preparar los datos de los leads.
    ruta: Ruta del archivo CSV que contiene los datos de los leads.
"""
def cargar_datos(ruta):
    """Lee el CSV y devuelve el DataFrame."""
    try:
        datos = pd.read_csv(ruta) 
        return datos 
    except FileNotFoundError:
        print(f"No se encontro el archivo: {ruta}")
        return None

"""
    Función para agregar columnas de año y mes, y limpiar los nombres de sedes, carreras, estados y origenes.
    df: DataFrame con los datos de los leads.
"""
def agregar_anio_mes(df):
     if not df is None:
        df["Fecha"] = pd.to_datetime(df["Fecha"],dayfirst=True)
        
        df["Anio"] = df["Fecha"].dt.year
        df["Mes"] = df["Fecha"].dt.month
        
        # Limpiar nombres de sedes
        df["Sede"] = (
            df["Sede"]
            .str.strip()
            .str.upper()
        )
        
        # Limpiar nombres de carreras
        df["Carrera"] = (
            df["Carrera"]
            .str.replace(r"\s*\[[^\]]*\]", "", regex=True)
            .str.strip()
            .str.upper()
        )
        
        # Limpiar nombres de estados
        df["Estado"] = (
                df["Estado"]
            .str.strip()
            .str.upper()
        )
        
        # Limpiar nombres de origenes
        df["Origen"] = (
            df["Origen"]
            .str.strip()
            .str.upper()
        )
        
        columnas = ["Sede", "Carrera", "Origen", "Estado", "Anio", "Mes"]
        df = df.loc[:,columnas]
     return df 

"""
    Función principal para preparar los datos.
    Carga el CSV, agrega columnas de año y mes,
    y limpia los nombres de sedes, carreras, estados y origenes.
"""
def preparar_datos():
     datos = cargar_datos(RUTA)
     datos = agregar_anio_mes(datos)
     return datos  

"""
    Punto de entrada principal para ejecutar el análisis de datos.
"""
if __name__ == "__main__":
    print("Este es datos.py: la unica puerta de entrada a los datos")
    print(preparar_datos().head())
    
   