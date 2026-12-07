"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd
import numpy as np

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

datos['Razon'] = round(datos['Nacimientos'] / datos['Defunciones'],2)

print(datos.head())

filtro = datos['Razon'] < 2 
columnas = ['Año','Razon']
pocos = datos.loc[filtro,columnas]

print("Nacimientos razón menor 2:\n",pocos)


orden = datos.sort_values("Nacimientos", ascending = False)
columnas = ['Año','Nacimientos']
top5 = orden[columnas]

print("Los 5 años con más nacimientos: \n",top5.head())

 
datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"] 

filtro = datos["Saldo"].idxmin()

anio_menor_saldo = datos.loc[filtro]

print(f"El año con menor saldo es: {anio_menor_saldo['Año']:.0f} con un saldo de: {anio_menor_saldo['Saldo']:,.0f}")


 