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


def grafico_sede(resultado):

    if resultado is None:
        st.info("No hay datos para mostrar.")
        return

    sede, carrera, cantidad = resultado

    df = pd.DataFrame({
        "Sede": [sede],
        "Carrera": [carrera],
        "Cantidad": [cantidad]
    })

    st.subheader("Detalle del resultado")

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Gráfico de barras")

    st.bar_chart(
        df,
        x="Carrera",
        y="Cantidad"
    )