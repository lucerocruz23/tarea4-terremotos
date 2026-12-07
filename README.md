# Actividad Sísmica Global: Terremotos Significativos (1965–2016)

Dashboard interactivo desarrollado en Streamlit para comunicar los resultados del Análisis Exploratorio de Datos (EDA) sobre más de 23.400 eventos sísmicos significativos ocurridos a nivel mundial entre 1965 y 2016. El objetivo de la aplicación es presentar patrones geoespaciales y estadísticos de forma visual e intuitiva para audiencias no técnicas y tomadores de decisiones.

El conjunto de datos proviene del Servicio Geológico de los Estados Unidos (USGS) (`earthquakes-23k.csv`) y permite explorar la distribución de las magnitudes en escala de Richter y la ubicación geográfica de los epicentros mediante filtros dinámicos por rango de latitud e intensidad.

## Dashboard Publicado
🔗 **Enlace a la aplicación:** https://tarea4-terremotos-lucero.streamlit.app/

## Captura de Pantalla
![Captura del Dashboard](captura_dashboard.png)

## Hallazgos Principales
* **Concentración tectónica:** La actividad sísmica global no es uniforme; la mayoría de los eventos se concentran en márgenes de placas activas como el Cinturón de Fuego del Pacífico.
* **Independencia entre latitud y potencia:** La magnitud promedio se mantiene alrededor de 5,88 grados en escala de Richter independientemente de si el sismo ocurre en latitudes bajas o altas.
* **Diferencia estadística entre extremos:** Aunque la diferencia numérica es pequeña (5,85 frente a 5,90), la prueba *t* de Student confirma que no se debe al azar debido al gran volumen de registros analizados.
* **Enfoque preventivo:** La gestión del riesgo debe priorizar las zonas ubicadas sobre fallas tectónicas activas y la vulnerabilidad de la infraestructura local.

## Instalación y Ejecución Local
1. Clonar este repositorio:
   ```bash
   git clone [https://github.com/lucerocruz23/tarea4-terremotos.git](https://github.com/lucerocruz23/tarea4-terremotos.git)
   cd tarea4-terremotos


**Nombre:** Lucero Cruz López
**Curso:** Programación para el análisis de datos
**Universidad:** Universidad Nacional Abierta y a Distancia


