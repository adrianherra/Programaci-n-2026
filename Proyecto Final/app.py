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
from analisis import resumen, por_categoria, por_sede

"""
    Funciones para mostrar gráficos y detalles de los datos en la aplicación Streamlit.
    datos: Diccionario con los datos a mostrar.
    columna: Nombre de la columna para mostrar en el detalle.
"""
from graficos import (
    mostrar_detalle,
    grafico_barras,
    grafico_pastel,
    grafico_categoria
)

"""
    Función principal de la aplicación Streamlit.
    Configura la página, carga los datos y muestra las opciones de análisis.
"""
def main():

    # =====================================
    # CONFIGURACIÓN DE LA PÁGINA
    # =====================================

    st.set_page_config(
        page_title="Universidad Castro Carazo",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # =====================================
    # ENCABEZADO PRINCIPAL
    # =====================================

    st.title("Universidad Castro Carazo")

    st.subheader(
        "Análisis de prospectos relacionados con Salesforce"
    )

    st.divider()

    # =====================================
    # CARGAR DATOS
    # =====================================

    df = preparar_datos()

    if df is None:
        st.error("No se pudieron cargar los datos.")
        st.stop()

    if df.empty:
        st.warning("El archivo no contiene registros.")
        st.stop()

    # =====================================
    # MENÚ LATERAL
    # =====================================

    with st.sidebar:

        # Logo centrado
        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            logo = Path(__file__).parent / "logo.png"

            if logo.exists():
                st.image(
                    str(logo),
                    use_container_width=True
                )

        st.divider()

        st.title("Menú principal")

        opcion = st.radio(
            "Seleccione una opción",
            [
                "Resumen",
                "Análisis por categoría",
                "Análisis por sede"
            ]
        )

        st.divider()

        # =====================================
        # FILTROS
        # =====================================

        st.subheader("Filtros")

        anios = sorted(
            df["Anio"].dropna().astype(int).unique().tolist()
        )

        anio = st.selectbox(
            "Seleccione el año",
            ["Todos"] + anios
        )

        mes = st.selectbox(
            "Seleccione el mes",
            ["Todos"] + list(range(1, 13))
        )

    # =====================================
    # CONVERTIR FILTROS
    # =====================================

    TODOS = {
        "Todos": None
    }
    
    anio = TODOS.get(anio, anio)
    mes = TODOS.get(mes, mes)
    
       
    # =====================================
    # OPCIÓN RESUMEN
    # =====================================

    if opcion == "Resumen":

        st.header("Resumen general de prospectos")

        datos = resumen(df, anio, mes)

        # =====================================
        # INDICADORES
        # =====================================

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

        # =====================================
        # TABLAS DE DETALLE
        # =====================================

        st.subheader("Detalle de prospectos")

        categorias = {
            "Sedes": ("sedes", "Sede"),
            "Carreras": ("carreras", "Carrera"),
            "Orígenes": ("origenes", "Origen"),
            "Estados": ("estados", "Estado")
        }

        tabs = st.tabs(list(categorias.keys()))

        for tab, (titulo, (clave, columna)) in zip(
            tabs,
            categorias.items()
        ):

            with tab:

                st.metric(
                    f"Total de {titulo.lower()}",
                    datos[clave]["cantidad"]
                )

                mostrar_detalle(
                    datos[clave]["detalle"],
                    columna
                )

        st.divider()

        # =====================================
        # GRÁFICOS DEL RESUMEN
        # =====================================

        st.subheader("Gráficos del resumen")

        categorias_graficos = {
            "Sedes": "sedes",
            "Carreras": "carreras",
            "Orígenes": "origenes",
            "Estados": "estados"
        }

        tabs_graficos = st.tabs(
            list(categorias_graficos.keys())
        )

        for tab, (titulo, clave) in zip(
            tabs_graficos,
            categorias_graficos.items()
        ):

            with tab:

                detalle = datos[clave]["detalle"]

                col1, col2 = st.columns(2)

                with col1:
                    grafico_barras(
                        detalle,
                        f"Prospectos por {titulo.lower()}"
                    )

                with col2:
                    grafico_pastel(
                        detalle,
                        f"Distribución por {titulo.lower()}"
                    )

    # =====================================
    # OPCIÓN ANÁLISIS POR CATEGORÍA
    # =====================================

    elif opcion == "Análisis por categoría":

        st.header("Análisis por categoría")

        st.write(
            "Consulte las cinco categorías con mayor "
            "cantidad de prospectos."
        )

        # Seleccionar categoría
        categoria = st.selectbox(
            "Seleccione la categoría",
            [
                "Sede",
                "Carrera",
                "Origen",
                "Estado"
            ]
        )

        # Ejecutar función de analisis.py
        resultado = por_categoria(
            df,
            categoria,
            anio,
            mes
        )

        if resultado is not None and not resultado.empty:

            grafico_categoria(
                resultado,
                categoria
            )

        else:
            st.info(
                "No hay datos disponibles para los filtros seleccionados."
            )

    # =====================================
    # OPCIÓN ANÁLISIS POR SEDE
    # =====================================

    elif opcion == "Análisis por sede":

        st.header("Análisis por sede")

        st.write(
            "Consulte la sede y carrera con mayor "
            "o menor cantidad de prospectos."
        )

        # Seleccionar tipo de análisis
        tipo = st.radio(
            "Seleccione el tipo de análisis",
            [
                "Mayor cantidad",
                "Menor cantidad"
            ],
            horizontal=True
        )

        # Convertir selección a índice
        if tipo == "Mayor cantidad":
            indice = 1
        else:
            indice = 0

        # Ejecutar función de analisis.py
        resultado = por_sede(
            df,
            anio,
            mes,
            indice
        )

        if resultado is not None:

            sede, carrera, cantidad = resultado

            st.divider()

            # =====================================
            # INDICADORES
            # =====================================

            st.subheader("Resultado del análisis")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Cantidad de prospectos",
                cantidad
            )

            with col2:
                st.write("**Sede**")
                st.write(sede)

            with col3:
                st.write("**Carrera**")
                st.write(carrera)

            st.divider()

        else:
            st.info(
                "No hay datos disponibles para los filtros seleccionados."
            )

"""
    función principal de la aplicación Streamlit.
    Configura la página, carga los datos y muestra las opciones de análisis.
"""
if __name__ == "__main__":
    main()