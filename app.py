import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats

st.set_page_config(page_title="Sismos Significativos 1965-2016", layout="wide")

@st.cache_data
def cargar_datos():
    df = pd.read_csv("earthquakes-23k.csv")
    if "Latitude" not in df.columns and "latitude" in df.columns:
        df.rename(columns={
            "latitude": "Latitude",
            "longitude": "Longitude",
            "magnitude": "Magnitude",
            "depth": "Depth",
            "type": "Type"
        }, inplace=True)
    df["rango_Latitude"] = pd.qcut(
        df["Latitude"],
        q=4,
        labels=["Bajo", "Medio-Bajo", "Medio-Alto", "Alto"]
    )
    return df

df = cargar_datos()

# Barra lateral con filtros
with st.sidebar:
    st.header("Filtros")
    rangos = st.multiselect(
        "Rango de Latitud",
        options=["Bajo", "Medio-Bajo", "Medio-Alto", "Alto"],
        default=["Bajo", "Medio-Bajo", "Medio-Alto", "Alto"]
    )
    mag_min = float(df["Magnitude"].min())
    mag_max = float(df["Magnitude"].max())
    rango_mag = st.slider(
        "Magnitud (Escala Richter)",
        min_value=mag_min,
        max_value=mag_max,
        value=(mag_min, mag_max)
    )

dff = df[
    df["rango_Latitude"].isin(rangos) &
    df["Magnitude"].between(*rango_mag)
]

st.title("Actividad Sísmica Global: Terremotos Significativos (1965–2016)")
st.caption(f"Mostrando {len(dff):,} de {len(df):,} sismos registrados según los filtros activos.")

# Métricas principales
c1, c2, c3, c4 = st.columns(4)
c1.metric("Registros", f"{len(dff):,}")
c2.metric("Magnitud media", f"{dff['Magnitude'].mean():.2f}" if len(dff) > 0 else "N/A")
c3.metric("Desviación estándar", f"{dff['Magnitude'].std():.2f}" if len(dff) > 1 else "N/A")
c4.metric("Magnitud máxima", f"{dff['Magnitude'].max():.1f}" if len(dff) > 0 else "N/A")

# Secciones en pestañas
tab_exp, tab_vis, tab_val, tab_hal = st.tabs([
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

with tab_exp:
    st.subheader("Tabla de registros filtrados")
    st.dataframe(dff, use_container_width=True)
    st.subheader("Resumen estadístico")
    st.dataframe(dff[["Latitude", "Longitude", "Magnitude"]].describe().T, use_container_width=True)

with tab_vis:
    col_a, col_b = st.columns(2)
    with col_a:
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        sns.countplot(data=dff, x="rango_Latitude", palette="viridis", hue="rango_Latitude", legend=False, ax=ax1)
        ax1.set_title("Cantidad de sismos por rango de latitud")
        ax1.set_xlabel("Rango de Latitud")
        ax1.set_ylabel("Número de sismos")
        st.pyplot(fig1)

        fig3, ax3 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=dff, x="Longitude", y="Latitude", alpha=0.4, color="darkblue", ax=ax3)
        ax3.set_title("Distribución geográfica de los epicentros")
        ax3.set_xlabel("Longitud (Grados)")
        ax3.set_ylabel("Latitud (Grados)")
        st.pyplot(fig3)

    with col_b:
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.violinplot(data=dff, x="rango_Latitude", y="Magnitude", palette="viridis", hue="rango_Latitude", legend=False, ax=ax2)
        ax2.set_title("Distribución de magnitud por rango de latitud")
        ax2.set_xlabel("Rango de Latitud")
        ax2.set_ylabel("Magnitud (Escala Richter)")
        st.pyplot(fig2)

with tab_val:
    st.subheader("Comparación de magnitud entre latitud 'Bajo' y 'Alto' (Prueba t)")
    grupo_bajo = dff[dff["rango_Latitude"] == "Bajo"]["Magnitude"].dropna()
    grupo_alto = dff[dff["rango_Latitude"] == "Alto"]["Magnitude"].dropna()

    if len(grupo_bajo) > 1 and len(grupo_alto) > 1:
        t_stat, p_val = stats.ttest_ind(grupo_bajo, grupo_alto, equal_var=False)
        if p_val < 0.05:
            st.success(
                f"La magnitud promedio en latitud 'Alto' ({grupo_alto.mean():.2f}) difiere de la de latitud 'Bajo' "
                f"({grupo_bajo.mean():.2f}). Esta diferencia no se debe al azar."
            )
        else:
            st.info("Con los filtros actuales no se observa una diferencia significativa entre ambas zonas.")

        with st.expander("Detalle técnico"):
            st.write(f"- Grupo 'Bajo': n = {len(grupo_bajo)}, media = {grupo_bajo.mean():.4f}")
            st.write(f"- Grupo 'Alto': n = {len(grupo_alto)}, media = {grupo_alto.mean():.4f}")
            st.write(f"- Estadístico t = {t_stat:.4f} | p-value = {p_val:.4e}")
    else:
        st.warning("Selecciona tanto 'Bajo' como 'Alto' en el filtro de latitud para ejecutar la comparación.")

with tab_hal:
    st.markdown("""
    ### ¿Qué analicé?
    Revisé el registro histórico de más de 23.400 terremotos significativos ocurridos en todo el mundo entre 1965 y 2016, considerando su ubicación geográfica (latitud y longitud) y su intensidad medida en la escala de Richter.

    ### ¿Qué encontré?
    Los sismos no ocurren de manera uniforme en el planeta: la gran mayoría se concentra en franjas específicas asociadas con los bordes de las placas tectónicas, como el Cinturón de Fuego del Pacífico. Además, la intensidad promedio de los terremotos se mantiene alrededor de 5,88 grados sin importar si ocurren en el hemisferio norte o en el hemisferio sur.

    ### ¿Qué significa?
    La ubicación geográfica determina en gran medida dónde es más probable que ocurra un sismo, pero estar más al norte o más al sur no garantiza que un terremoto sea más débil. Cualquier zona sísmica activa puede experimentar eventos de alta intensidad.

    ### ¿Qué se recomendaría?
    Priorizar la actualización y el cumplimiento estricto de normas de construcción sismorresistente en las regiones ubicadas sobre márgenes tectónicos activos, enfocando los planes de prevención y respuesta ante emergencias en la densidad poblacional y vulnerabilidad de la infraestructura local.
    """)

    c_h1, c_h2 = st.columns(2)
    with c_h1:
        fig_h1, ax_h1 = plt.subplots(figsize=(6, 4))
        sns.histplot(df["Magnitude"], bins=25, color="steelblue", ax=ax_h1)
        ax_h1.set_title("Frecuencia de terremotos según su intensidad")
        ax_h1.set_xlabel("Intensidad del sismo (Escala Richter)")
        ax_h1.set_ylabel("Cantidad de terremotos")
        st.pyplot(fig_h1)
    with c_h2:
        fig_h2, ax_h2 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=df, x="Longitude", y="Latitude", alpha=0.3, color="darkred", ax=ax_h2)
        ax_h2.set_title("Mapa global de zonas con mayor actividad sísmica")
        ax_h2.set_xlabel("Longitud geográfica (Grados)")
        ax_h2.set_ylabel("Latitud geográfica (Grados)")
        st.pyplot(fig_h2)