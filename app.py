import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Aplicación desde GitHub",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Ejemplo de aplicación Streamlit")

st.write(
    """
Esta aplicación fue diseñada para ejecutarse directamente desde un repositorio de GitHub.
"""
)

st.header("Datos de ejemplo")

n = st.slider(
    "Número de registros",
    10,
    500,
    100
)

df = pd.DataFrame({
    "x": np.arange(n),
    "y": np.random.randn(n).cumsum()
})

st.dataframe(df)

st.line_chart(df.set_index("x"))

st.success("La aplicación funciona correctamente.")