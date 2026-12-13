import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Beijing Air Quality Dashboard", layout="wide")
sns.set(style="whitegrid")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("dashboard/main_data.csv")
    df['datetime'] = pd.to_datetime(df['datetime'])
    return df

df = load_data()

# Sidebar Filter
st.sidebar.header("Filter Data")
min_date = df['datetime'].min().date()
max_date = df['datetime'].max().date()

start_date, end_date = st.sidebar.date_input(
    "Rentang Waktu",
    value=[min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

stations = sorted(df['station'].unique())
selected_stations = st.sidebar.multiselect(
    "Pilih Stasiun",
    options=stations,
    default=stations
)

# Filter DataFrame
filtered_df = df[
    (df['datetime'].dt.date >= start_date) &
    (df['datetime'].dt.date <= end_date) &
    (df['station'].isin(selected_stations))
]

# Header
st.title("Beijing Air Quality Analysis Dashboard (2013–2017)")
st.markdown("Dashboard interaktif untuk memantau tren polutan **$PM_{2.5}$**, pengaruh faktor meteorologi, dan distribusi kategori kualitas udara.")

# KPI Metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Rata-rata PM2.5", f"{filtered_df['PM2.5'].mean():.2f} µg/m³")
with col2:
    st.metric("Maksimum PM2.5", f"{filtered_df['PM2.5'].max():.2f} µg/m³")
with col3:
    st.metric("Rata-rata Suhu (TEMP)", f"{filtered_df['TEMP'].mean():.1f} °C")
with col4:
    st.metric("Rata-rata Kecepatan Angin", f"{filtered_df['WSPM'].mean():.2f} m/s")

st.markdown("---")

# 1. Rata-rata PM2.5 per Stasiun & Musim
st.subheader("1. Perbandingan PM2.5 Antar Stasiun dan Musim")
col_left, col_right = st.columns(2)

with col_left:
    station_avg = filtered_df.groupby('station')['PM2.5'].mean().sort_values(ascending=False).reset_index()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x='PM2.5', y='station', data=station_avg, palette='Blues_r', ax=ax)
    ax.set_title("Rata-rata PM2.5 per Stasiun")
    ax.set_xlabel("PM2.5 (µg/m³)")
    ax.set_ylabel("Stasiun")
    st.pyplot(fig)

with col_right:
    season_order = ['Spring', 'Summer', 'Autumn', 'Winter']
    season_avg = filtered_df.groupby('season')['PM2.5'].mean().reindex(season_order).reset_index()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x='season', y='PM2.5', data=season_avg, palette='viridis', ax=ax)
    ax.set_title("Rata-rata PM2.5 per Musim")
    ax.set_xlabel("Musim")
    ax.set_ylabel("PM2.5 (µg/m³)")
    st.pyplot(fig)

# 2. Korelasi Meteorologi & Kategori AQI
st.subheader("2. Korelasi Faktor Meteorologi & Kategori Kualitas Udara (Binning)")
col_left2, col_right2 = st.columns(2)

with col_left2:
    corr = filtered_df[['PM2.5', 'TEMP', 'PRES', 'DEWP', 'RAIN', 'WSPM']].corr()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Korelasi PM2.5 dengan Variabel Cuaca")
    st.pyplot(fig)

with col_right2:
    bins = [-1, 12.0, 35.4, 55.4, 150.4, 250.4, 1000]
    labels = ['Good', 'Moderate', 'Unhealthy (Sens.)', 'Unhealthy', 'Very Unhealthy', 'Hazardous']
    aqi_cat = pd.cut(filtered_df['PM2.5'], bins=bins, labels=labels)
    aqi_pct = aqi_cat.value_counts(normalize=True).reindex(labels) * 100

    fig, ax = plt.subplots(figsize=(8, 5))
    palette_aqi = ['#2CA02C', '#FFD700', '#FF7F0E', '#D62728', '#9467BD', '#8C564B']
    sns.barplot(x=aqi_pct.index, y=aqi_pct.values, palette=palette_aqi, ax=ax)
    ax.set_title("Distribusi Kategori Kualitas Udara (%)")
    ax.set_ylabel("Persentase (%)")
    ax.tick_params(axis='x', rotation=20)
    st.pyplot(fig)

st.caption("Copyright © 2026 - Proyek Analisis Data")