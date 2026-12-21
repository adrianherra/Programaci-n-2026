"""
    UNIVERSIDAD CASTRO CARAZO
    PROYECTO FINAL: Analisis de datos de los leads - Salesforce
    
    Nombre: Adrián Herra Vargas
    Archivo: readme.md
    Versión: 1.0
""" 


📊 Proyecto de Análisis de Datos

Aplicación desarrollada en Python utilizando Pandas, Matplotlib y Streamlit para procesar, analizar y visualizar información mediante una interfaz web interactiva.

📋 Descripción
El proyecto permite analizar datos, aplicar filtros y visualizar resultados mediante indicadores, tablas y gráficos.
cdFuncionalidades basados en la Medición indicadores de casos creados como prospectos en la plataforma Salesforce de la Universidad Castro Carazo, el objetivo es analizar, cuales carreras y sedes tiene más auge a nivel de prospectación.   

- Carga y procesamiento de datos desde archivos CSV.
- Limpieza y preparación de la información.
- Análisis estadístico de los datos.
- Filtros por año y mes.
- Visualización de resultados mediante tablas.
- Generación de gráficos de barras y tendencias.
- Interfaz web interactiva desarrollada con Streamlit.
🛠️ Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
📁 Estructura del proyecto

- app.py: Aplicación principal desarrollada con Streamlit.
- datos.py: Carga, limpieza y preparación de los datos.
- analisis.py: Funciones para analizar la información.
- graficos.py: Funciones para generar gráficos.
- README.md: Documentación del proyecto.

⚙️ Requisitos
    Tener instalado Python y las bibliotecas necesarias.
    Para instalar las dependencias, ejecutar:

    pip install streamlit pandas numpy matplotlib

🚀 Ejecución del proyecto
    1. Abrir el proyecto
    Abrir la carpeta del proyecto en Visual Studio Code.
   
    2. Abrir la terminal
    Desde Visual Studio Code, seleccionar:
    Terminal → Nuevo terminal
   
    3. Ejecutar la aplicación
    Escribir el siguiente comando:

    streamlit run app.py
   
    4. Visualizar la aplicación
    Una vez ejecutado el comando, Streamlit iniciará un servidor local.
    Generalmente, la aplicación estará disponible en:

    http://localhost:8501

📈 Visualización de resultados
La aplicación permite consultar información mediante:

- Indicadores estadísticos.
- Tablas de resultados.
- Gráficos interactivos.
- Filtros por año y mes.

🛑 Detener la aplicación
    Para detener el servidor de Streamlit, presionar:
    Ctrl + C
    en la terminal donde se está ejecutando.
