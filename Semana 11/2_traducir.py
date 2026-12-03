"""Parte 3 — Traducir entre los dos lentes.

Cada ejercicio trae una versión resuelta y usted escribe la otra.
Use SU propio código; verificar.py comprueba el resultado.
"""
import pandas as pd


# --- Ejercicio A: de Python nativo a Pandas ----------------------------
def contar_aprobados_nativo(filas: list, minimo: float) -> int:
    """Versión resuelta. 'filas' es una lista de diccionarios con 'promedio'."""
    cantidad = 0
    for fila in filas:
        if int(fila) >= minimo:
            cantidad += 1
    return cantidad

   
def contar_aprobados_pandas(df: pd.DataFrame, minimo: float) -> int:
    """TODO: haga lo mismo con Pandas, en una sola línea."""
    resultado = (df["examen"] >= minimo).sum()
    return resultado
   

# --- Ejercicio B: de Pandas a Python nativo ----------------------------
def promedio_examen_pandas(df: pd.DataFrame) -> float:
    """Versión resuelta."""
    return df["examen"].mean()


def promedio_examen_nativo(filas: list) -> float:
    """TODO: haga lo mismo con un ciclo for y un acumulador.
    'filas' es una lista de diccionarios con la clave 'examen'."""
    promedio = 0
    for fila in filas:
        promedio += int(fila)
    resultado = promedio / len(filas)
    return resultado


lista = ['80', '90', '70', '85', '60', '75', '95', '50']
# converción de lista a DataFrame esto se tuvo que hacer la conversión 
# porque la función contar_aprobados_pandas recibe un DataFrame y no una lista    
df = pd.DataFrame(lista, columns=["examen"]).astype(int)

print(f"Contador de aprobados nativo: {contar_aprobados_nativo(lista, 70)}") 
print(f"Contador de aprobados pandas: {contar_aprobados_pandas(df, 70)}") 
 
print(f"\nPromedio examen pandas: {promedio_examen_pandas(df)}")
print(f"Promedio examen nativo: {promedio_examen_nativo(lista)}")
