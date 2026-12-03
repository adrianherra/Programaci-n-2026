"""Investigación, Parte B — Reto

SE PIDE
    Complete resumen_grupo_b(df). Debe devolver una TUPLA (cantidad, promedio):
      - cantidad: estudiantes del grupo B con examen mayor o igual a 70
      - promedio: promedio del examen de TODO el grupo B, con 2 decimales
    Pista: filtre el grupo con df[df["grupo"] == "B"] y trabaje sobre ese resultado.

Ejecute desde la carpeta material_investigacion:  python reto.py
"""
import pandas as pd

from pathlib import Path
 
def resumen_grupo_b(df):
    """Devuelve (cantidad, promedio) del grupo B."""
    # su código aquí
    grupo_b = df[df["grupo"] == "B"] 
    filtro = grupo_b["examen"] >= 70
    cantidad = len(grupo_b[filtro])
    promedio = float(round(grupo_b["examen"].mean(),2))         
    return (cantidad, promedio)
  

if __name__ == "__main__":
    ARCHIVO_CSV = Path(__file__).with_name("notas.csv")
    notas = pd.read_csv(ARCHIVO_CSV)  
    print("Resultado:", resumen_grupo_b(notas))
