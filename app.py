import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
df = pd.read_csv('car_sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Dashboard Title
st.set_page_config(page_title="AutoDrive Insights", layout="wide")
st.title("🚗 Car Company Sales Dashboard")

# --- SIDEBAR FILTERS ---
st.sidebar.header("Filters")
brand_filter = st.sidebar.multiselect("Select Brand:", options=df['Brand'].unique(), default=df['Brand'].unique())
region_filter = st.sidebar.multiselect("Select Region:", options=df['Region'].unique(), default=df['Region'].unique())

# Filter Data
df_selection = df.query("Brand == @brand_filter & Region == @region_filter")

# --- KPI METRICS ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Revenue", f"${df_selection['Total_Revenue'].sum():,.0f}")
with col2:
    st.metric("Units Sold", f"{df_selection['Units_Sold'].sum():,}")
with col3:
    st.metric("Avg Price", f"${df_selection['Price'].mean():,.0f}")

# --- CHARTS ---
st.markdown("---")
c1, c2 = st.columns(2)

with c1:
    # Sales by Brand
    fig_brand = px.bar(df_selection.groupby('Brand')['Total_Revenue'].sum().reset_index(), 
                       x='Brand', y='Total_Revenue', title="Revenue by Brand", color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig_brand, use_container_width=True)

with c2:
    # Sales Trend
    df_trend = df_selection.resample('M', on='Date')['Total_Revenue'].sum().reset_index()
    fig_trend = px.line(df_trend, x='Date', y='Total_Revenue', title="Monthly Sales Trend")
    st.plotly_chart(fig_trend, use_container_width=True)