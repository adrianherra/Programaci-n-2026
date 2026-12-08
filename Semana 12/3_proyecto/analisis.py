"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE con return. No use print ni input
dentro de ellas, ni lea el CSV aquí.

  GUIADA
  filtrar_periodo(datos, inicio, fin)
      Registros con año entre inicio y fin (incluidos).

  RETOS
  anios_saldo_menor(datos, limite)
      La tabla ya trae la columna "Saldo". Devuelve las filas con Saldo menor que limite,
      solo con las columnas "Año" y "Saldo".

  resumen(datos)
      Devuelve un diccionario con estas claves exactas:
      "anios" (cantidad de registros), "total_nacimientos",
      "total_defunciones", "promedio_nacimientos"

  anio_mayor(datos, columna)
      Devuelve una tupla (año, valor) del registro con el valor más alto en esa columna.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe sus funciones.

Compruebe: python verificar.py analisis
"""

# Escriba TODO su código debajo de esta línea
from datos import cargar_datos, agregar_saldo
 

def filtrar_periodo(datos, inicio, fin):
    filtro = (datos["Año"] >= inicio) & (datos["Año"] <= fin)
    return datos.loc[filtro]
  
def anios_saldo_menor(datos, limite):
    filtro = datos['Saldo'] < limite 
    columnas = ['Año','Saldo']
    datos = datos.loc[filtro,columnas] 
    return datos

def resumen(datos):
    resultado = {
        "anios": len(datos),
        "total_nacimientos": datos["Nacimientos"].sum(),
        "total_defunciones": datos["Defunciones"].sum(),
        "promedio_nacimientos": datos["Nacimientos"].mean()
    }       
    return resultado

def anio_mayor(datos, columna):
    fila = datos.loc[datos[columna].idxmax()]
    datos = (fila["Año"], fila[columna])
    return datos


if __name__ == "__main__":
    datos = cargar_datos()
    datos = agregar_saldo(datos) 
    if datos is not None:
        periodo = filtrar_periodo(datos, 1960,1962)
        saldo_menor = anios_saldo_menor(datos,33000)
        print(periodo)
        print(saldo_menor.head())

