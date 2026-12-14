"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    
    Nombre: Adrián Herra Vargas
    Archivo: app.py
    Versión: 1.0
"""
from pathlib import Path
import streamlit as st

from datos import preparar_datos
from analisis import resumen
#from graficos import grafico_barras, mostrar_detalle


def main():
    # Configuración de la página
    st.set_page_config(
        page_title="Universidad Castro Carazo",
        page_icon="🎓",
        layout="wide"
    )    
    
    # Encabezado
    logo = Path(__file__).parent / "logo.png"

    if logo.exists():
        st.image(str(logo), width=180)

    st.title("Universidad Castro Carazo")
    st.subheader(
        "Análisis de prospectos relacionados al Salesforce"
    )

    st.divider()

    # Cargar datos
    df = preparar_datos()
    
    if df is None:
        st.error("No se pudieron cargar los datos.")
        st.stop()
    # Menú lateral
    st.sidebar.title("Menú principal")

    opcion = st.sidebar.radio(
        "Seleccione una opción",
        [
            "Resumen",
            "Análisis por categoría",
            "Análisis por sede"
        ]
    )

    # Filtros
    st.sidebar.divider()
    st.sidebar.subheader("Filtros")

    anios = sorted(df["Anio"].dropna().unique().tolist())

    anio = st.sidebar.selectbox(
        "Seleccione el año",
        ["Todos"] + anios
    )

    mes = st.sidebar.selectbox(
        "Seleccione el mes",
        ["Todos"] + list(range(1, 13))
    )

    # Convertir filtros
    if anio == "Todos":
        anio = None

    if mes == "Todos":
        mes = None

    # Opción Resumen
    if opcion == "Resumen":

        st.header("Resumen general de prospectos")

        datos = resumen(df, anio, mes)

        # Indicadores principales
        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Prospectos",
            datos["prospectos"]
        )

        col2.metric(
            "Sedes",
            datos["sedes"]["cantidad"]
        )

        col3.metric(
            "Carreras",
            datos["carreras"]["cantidad"]
        )

        col4.metric(
            "Orígenes",
            datos["origenes"]["cantidad"]
        )

        col5.metric(
            "Estados",
            datos["estados"]["cantidad"]
        )

        st.divider()

        # Detalles
        st.divider()

        
    elif opcion == "Análisis por categoría":
        st.header("Análisis por categoría")
        st.info("Esta opción se implementará próximamente.")

    elif opcion == "Análisis por sede":
        st.header("Análisis por sede")
        st.info("Esta opción se implementará próximamente.")

if __name__ == "__main__":
    main()    