"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    
    Nombre: Adrián Herra Vargas
    Archivo: analisis.py
    Versión: 1.0
"""    
import numpy as np
import pandas as pd
 
"""
    Función para generar un resumen de los datos de los leads.
    df: DataFrame con los datos de los leads.
    anio: Año específico para filtrar los datos (opcional).
    mes: Mes específico para filtrar los datos (opcional).
"""
def resumen(df, anio=None, mes=None):
    if anio is not None and mes is not None:
        df = df.loc[(df["Anio"] == anio) & (df["Mes"] == mes)]

    elif anio is not None:
        df = df.loc[df["Anio"] == anio]

    elif mes is not None:
        df = df.loc[df["Mes"] == mes]
    resumen = {
        "prospectos": len(df),
        "sedes": {
            "cantidad": df["Sede"].nunique(),
            "detalle": df["Sede"].value_counts().to_dict()
        },
        "carreras": {
            "cantidad": df["Carrera"].nunique(),
            "detalle": df["Carrera"].value_counts().to_dict()
        },
        "origenes": {
            "cantidad": df["Origen"].nunique(),
            "detalle": df["Origen"].value_counts().to_dict()
        },
        "estados": {
            "cantidad": df["Estado"].nunique(),
            "detalle": df["Estado"].value_counts().to_dict()
        }
     }       
    return resumen

"""
    Función para obtener el top 5 de una categoría específica.
    df: DataFrame con los datos de los leads.
    categoria: Nombre de la columna para agrupar los datos.
    anio: Año específico para filtrar los datos (opcional).
    mes: Mes específico para filtrar los datos (opcional).
"""
def por_categoria(df, categoria, anio=None, mes=None):
    try:
       # Filtrar por año y mes
        if anio is not None and mes is not None:
            df = df.loc[(df["Anio"] == anio) & (df["Mes"] == mes)]
        elif anio is not None:
            df = df.loc[df["Anio"] == anio]
        elif mes is not None:
            df = df.loc[df["Mes"] == mes]
        resultado = (
            df.loc[:, categoria]
            .value_counts()
            .head(5)
            .to_frame(name="Cantidad")
        )
        condiciones = [
            resultado["Cantidad"] > 500,
            (resultado["Cantidad"] >= 100) & (resultado["Cantidad"] <= 500),
            resultado["Cantidad"] <= 99
        ]
        etiquetas = [
            "Alta demanda",
            "Media demanda",
            "Baja demanda"
        ]
        resultado["Indicador"] = np.select(
            condiciones,
            etiquetas,
            default="Sin datos"
        )
        return resultado
    except KeyError as error:
        print(f"Error: La columna {error} no existe.")
        return None

"""
    Función para obtener la sede y carrera con mayor o menor cantidad de leads.
    df: DataFrame con los datos de los leads.
    anio: Año específico para filtrar los datos (opcional).
    mes: Mes específico para filtrar los datos (opcional).
    indice: 1 para obtener la mayor cantidad, 0 para obtener la menor cantidad.
"""
def por_sede(df, anio=None, mes=None, indice=1):
    if anio is not None and mes is not None:
        df = df.loc[(df["Anio"] == anio) & (df["Mes"] == mes)]
    elif anio is not None:
        df = df.loc[df["Anio"] == anio]
    elif mes is not None:
        df = df.loc[df["Mes"] == mes]
    columnas = ["Sede", "Carrera"]
    resultado = (
        df.loc[:, columnas]
        .value_counts()
    )
    if resultado.empty:
        return None
    if indice == 1:
        sede, carrera = resultado.idxmax()
        cantidad = int(resultado.max())
    elif indice == 0:
        sede, carrera = resultado.idxmin()
        cantidad = int(resultado.min())
    else:
        return None
    return (sede, carrera, cantidad)
   
"""
    Bloque principal para ejecutar el análisis de datos.
"""   
if __name__ == "__main__":
     from datos import preparar_datos
     df = preparar_datos()
     print("\nResumen:",resumen(df,2026,10))
     #print("\nTop 5 por Carrera:",por_categoria(df,"Carrera",2026,7))   
     #print(por_sede(df,None,None,0))
      