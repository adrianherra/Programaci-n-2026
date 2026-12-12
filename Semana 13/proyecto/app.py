"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if __name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
from datos import preparar_datos

from analisis import (resumen, filtrar_periodo, anios_saldo_menor, anio_mayor, top_defunciones)

from graficos import graficar_tendencias

import matplotlib.pyplot as plt

def main():  
   df = preparar_datos()
   if df is None:
      input("NO puedo analizar, no se cargaro los datos... Enter salir")
      return
   else:  
      while True:
         print("\n---- SISTEMA DE ANÁLISIS DE NACIMIENTOS Y DEFUNCIONES ----")
         print("1 - Resumen general")
         print("2 - Ver un periodo")
         print("3 - Años con saldo menor que un límite")
         print("4 - Año récord de nacimientos y de defunciones")
         print("5 - El top 5 de defunciones")
         print("6 - Gráfico de tendencia")
         print("7 - Gráfico de un periodo")
         print("0 - Salir")
         opcion = input("Ingrese una opción: ")
         
         if opcion == "1":
            data = resumen(df)
            for indicador, valor in data.items():
               print(f"Indicador: {indicador}: {valor:,.0f}")
         elif opcion == "2":
            try:
               inicio = int(input("Ingrese el año inicial: "))
               fin = int(input("Ingrese el año final: "))
            except ValueError:
               print("Por favor, ingrese un número válido para los años.")
               continue      
            print(filtrar_periodo(df, fin, inicio))
         elif opcion == "3":
            try:
               limite = int(input("Ingrese el limite en años: "))
            except ValueError:
               print("Por favor, ingrese un número válido para los años.")
               continue      
            print(anios_saldo_menor(df, limite))
         elif opcion == "4":
            try:
               nacimientos = anio_mayor(df, "Nacimientos")
               defunciones = anio_mayor(df, "Defunciones")
            except KeyError:
               print("Error: No se encontró una columna en los datos.")
               continue      
            print("\n--- AÑOS RÉCORD ---")
            print(f"Año con más nacimientos: {nacimientos[0]}")
            print(f"Cantidad de nacimientos: {nacimientos[1]:,}")
            
            print(f"\nAño con más defunciones: {defunciones[0]}")
            print(f"Cantidad de defunciones: {defunciones[1]:,}")          
         elif opcion == "5":
            try:
               top5 = top_defunciones(df)
            except KeyError:
               print("Error: No se encontraron las columnas necesarias.")
            print("\n--- TOP 5 DE DEFUNCIONES ---")
            print(top5)  
         elif opcion == "6":
            graficar_tendencias(df)
            plt.show()
         elif opcion == "7":
            pass
         elif opcion == "0":
            input("Saliendo del programa... Presione Enter para continuar")
            break
         else:
            print("Opción no válida. Por favor, elija una opción del 0 al 7.")

if __name__ == "__main__":
    main()  