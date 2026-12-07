"""FILTRO 1 · RETO — Ahora usted
Cargue el CSV en la variable datos y cree estas variables:

  total_filas   cantidad de registros
  primer_anio   el año más antiguo
  ultimo_anio   el año más reciente
  ultimos       tabla con los últimos 5 registros

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Muestre las cuatro con print. Calcule todo: no escriba los números a mano.
RESULTADO ESPERADO: total_filas es 75.

Compruebe: python verificar.py r1
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

total_filas = len(datos)
primer_anio = datos["Año"].min() 
ultimo_anio = datos["Año"].max()
ultimos_anios = datos.tail(5)

print("Total filas", total_filas)
print("Primer año:", primer_anio)
print("Último año:", ultimo_anio)
print("Últimos 5 registros:\n", ultimos_anios) 


