import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de la página
# Se utiliza layout="wide" para aprovechar mejor el espacio y mejorar la visualización
st.set_page_config(page_title="Dashboard Supermarket", layout="wide")

# ==============================
# CARGA DE DATOS
# ==============================
# Se utiliza cache para mejorar el rendimiento evitando recargar el archivo en cada interacción
@st.cache_data
def load_data():
    df = pd.read_csv("data.csv")
    df['Date'] = pd.to_datetime(df['Date'])  # Conversión necesaria para análisis temporal
    return df

df = load_data()

# ==============================
# SIDEBAR (FILTROS)
# ==============================
# Los filtros permiten segmentar los datos y mejorar la exploración interactiva
st.sidebar.header("Filtros")

city = st.sidebar.multiselect(
    "Ciudad",
    df["City"].unique(),
    default=df["City"].unique()
)

product = st.sidebar.multiselect(
    "Línea de producto",
    df["Product line"].unique(),
    default=df["Product line"].unique()
)

gender = st.sidebar.multiselect(
    "Género",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

payment = st.sidebar.multiselect(
    "Método de pago",
    df["Payment"].unique(),
    default=df["Payment"].unique()
)

# ==============================
# FILTRADO
# ==============================
# Se crea un dataframe filtrado dinámicamente según las selecciones del usuario
df_filtered = df[
    (df["City"].isin(city)) &
    (df["Product line"].isin(product)) &
    (df["Gender"].isin(gender)) &
    (df["Payment"].isin(payment))
]

# ==============================
# TÍTULO
# ==============================
st.title("📊 Dashboard Supermarket Sales")

# ==============================
# MÉTRICAS
# ==============================
# Las métricas entregan una visión general rápida del desempeño del negocio
st.markdown("## Métricas generales")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Ventas totales", f"${df_filtered['Total'].sum():,.0f}")
col2.metric("📈 Promedio ventas", f"${df_filtered['Total'].mean():,.0f}")
col3.metric("🛒 Cantidad ventas", len(df_filtered))
col4.metric("⭐ Rating promedio", f"{df_filtered['Rating'].mean():.2f}")

# ==============================
# GRÁFICOS
# ==============================

c1, c2 = st.columns(2)

# Gráfico de líneas
# Permite analizar la evolución temporal de las ventas
with c1:
    st.subheader("Ventas en el tiempo")
    ventas = df_filtered.groupby("Date")["Total"].sum()
    st.line_chart(ventas)

# Gráfico de barras
# Permite comparar ventas entre categorías (líneas de producto)
with c2:
    st.subheader("Ventas por línea de producto")
    ventas_prod = df_filtered.groupby("Product line")["Total"].sum()
    st.bar_chart(ventas_prod)

# ==============================

c3, c4 = st.columns(2)

# Gráfico de barras (frecuencia)
# Muestra la proporción de uso de cada método de pago
with c3:
    st.subheader("Métodos de pago")
    payment_data = df_filtered["Payment"].value_counts()
    st.bar_chart(payment_data)

# Gráfico de barras
# Permite comparar el comportamiento de compra por género
with c4:
    st.subheader("Ventas por género")
    gender_data = df_filtered.groupby("Gender")["Total"].sum()
    st.bar_chart(gender_data)

# ==============================

# Matriz de correlación
# Permite identificar relaciones entre múltiples variables numéricas
st.subheader("Matriz de correlación")

fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(df_filtered.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig)

# ==============================

# Tabla de datos
# Permite inspeccionar los datos filtrados directamente
st.subheader("Vista de datos")
st.dataframe(df_filtered)

# ==============================
# FOOTER
# ==============================
st.markdown("---")
st.markdown("Dashboard interactivo desarrollado con Streamlit")