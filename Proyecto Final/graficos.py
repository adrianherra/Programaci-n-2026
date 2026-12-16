"""
 UNIVERSIDAD CASTRO CARAZO
 PROYECTO FINAL: Analisis de datos de los leads - Salesforce

 Nombre: Adrián Herra Vargas
 Archivo: graficos.py
 Versión: 1.0
"""

import streamlit as st
import pandas as pd
import plotly.express as px

"""
    Funciones para mostrar gráficos y detalles de los datos en la aplicación Streamlit.
    datos: Diccionario con los datos a mostrar.
    columna: Nombre de la columna para mostrar en el detalle.
"""
def mostrar_detalle(datos, columna):

    df = pd.DataFrame(
        list(datos.items()),
        columns=[columna, "Cantidad"]
    )

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

"""
    Función para mostrar un gráfico de barras en la aplicación Streamlit.
    datos: Diccionario con los datos a mostrar.
    titulo: Título del gráfico.
"""
def grafico_barras(datos, titulo):

    st.subheader(titulo)

    if not datos:
        st.info("No hay datos para mostrar.")
        return

    df = pd.DataFrame(
        list(datos.items()),
        columns=["Categoria", "Cantidad"]
    )

    st.bar_chart(
        df,
        x="Categoria",
        y="Cantidad"
    )

"""
    Función para mostrar un gráfico de pastel en la aplicación Streamlit.
    datos: Diccionario con los datos a mostrar.
    titulo: Título del gráfico.
"""
def grafico_pastel(datos, titulo):

    st.subheader(titulo)

    if not datos:
        st.info("No hay datos para mostrar.")
        return

    df = pd.DataFrame(
        list(datos.items()),
        columns=["Categoria", "Cantidad"]
    )

    figura = px.pie(
        df,
        names="Categoria",
        values="Cantidad",
        hole=0.3
    )

    figura.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

"""
    Función para mostrar un gráfico de barras y un gráfico de pastel en la aplicación Streamlit.
    resultado: DataFrame con los datos a mostrar.
    categoria: Nombre de la columna para mostrar en el detalle.
"""
def grafico_categoria(resultado, categoria):

    if resultado is None or resultado.empty:
        st.info("No hay datos para mostrar.")
        return

    df = resultado.reset_index()

    df.columns = [
        categoria,
        "Cantidad",
        "Indicador"
    ]

    st.subheader(f"Top 5 por {categoria}")

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Gráfico de barras")

    st.bar_chart(
        df,
        x=categoria,
        y="Cantidad"
    )

    st.subheader("Gráfico de pastel")

    figura = px.pie(
        df,
        names=categoria,
        values="Cantidad",
        hole=0.3
    )

    figura.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )


