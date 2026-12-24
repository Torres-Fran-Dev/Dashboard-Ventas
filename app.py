import polars as pl
import streamlit as st
import plotly.express as px
from datos import crear_ventas

st.set_page_config(page_title="Control de Ventas", layout="wide")

st.title("Control de Ventas")

df = crear_ventas()

# Filtro por producto
productos = sorted(df["producto"].unique().to_list())
seleccionados = st.multiselect("Filtrar producto", productos, default=productos, key="filtro_producto")
df = df.filter(pl.col("producto").is_in(seleccionados))

if df.is_empty():
    st.warning("Seleccioná al menos un producto")
    st.stop()

## Numeritos de arriba
total_vendido = df["total"].sum()
cantidad_ventas = df.height
top = df.group_by("producto").agg(pl.col("total").sum()).sort("total", descending=True).row(0)
producto_top = top[0]
producto_top_total = top[1]

col1, col2, col3 = st.columns(3)
col1.metric("Total vendido", f"$ {total_vendido:,}".replace(",", "."))
col2.metric("Cantidad de Ventas", cantidad_ventas)
col3.metric("Producto que más vende", producto_top, f"$ {producto_top_total:,}".replace(",", "."))

st.divider()

# Grafico 1 - Ventas por Producto
ventas_por_producto = df.group_by("producto").agg(pl.col("total").sum()).sort("total")

fig1 = px.bar(
    ventas_por_producto.to_pandas(),
    x="producto",
    y="total",
    title="Ventas por Producto",
    color="producto"
)
st.plotly_chart(fig1, use_container_width=True)

## Grafico 2 - Ventas por dia
ventas_por_dia = df.group_by("fecha").agg(pl.col("total").sum()).sort("fecha")

fig2 = px.line(
    ventas_por_dia.to_pandas(),
    x="fecha",
    y="total",
    title="Ventas por Dia"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Todas las ventas")

df_mostrar = df.to_pandas()
df_mostrar["precio"] = df_mostrar["precio"].apply(lambda x: f"$ {x:,}".replace(",", "."))
df_mostrar["total"] = df_mostrar["total"].apply(lambda x: f"$ {x:,}".replace(",", "."))
st.dataframe(df_mostrar, use_container_width=True)