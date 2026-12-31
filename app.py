
import streamlit as st
import pandas as pd
from charts import render_charts
from filters import apply_filters

st.set_page_config(
    page_title="AutoScope Dashboard",
    page_icon="🚗",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #F4F6F9;
}
[data-testid="stSidebar"] {
    background-color: #172B4D;
}
[data-testid="stSidebar"] * {
    color: white;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}
</style>
""", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv("data/train_v20240109.csv")
# Data Cleaning
df = df.drop_duplicates()

df["Manufacturer"] = df["Manufacturer"].fillna("Unknown")
df["Model"] = df["Model"].fillna("Unknown")
df["Fuel type"] = df["Fuel type"].fillna("Unknown")
df["Category"] = df["Category"].fillna("Unknown")
df["Gear box type"] = df["Gear box type"].fillna("Unknown")
# Fill missing numerical values
df["Levy"] = pd.to_numeric(df["Levy"], errors="coerce")
df["Levy"] = df["Levy"].fillna(df["Levy"].median())

df["Mileage"] = pd.to_numeric(
    df["Mileage"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

df["Mileage"] = df["Mileage"].fillna(df["Mileage"].median())

df["Engine volume"] = pd.to_numeric(
    df["Engine volume"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

df["Engine volume"] = df["Engine volume"].fillna(
    df["Engine volume"].median()
)
# Clean Production Year and Price
df["Prod. year"] = pd.to_numeric(
    df["Prod. year"], errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

# Remove rows with missing important values
df = df.dropna(
    subset=["Prod. year", "Price", "Mileage"]
)

# Reset index
df = df.reset_index(drop=True)
# Apply all filters
filtered_df = apply_filters(df)

# Header
st.title("🚗 AutoScope")
st.write("Used Car Market Analysis Dashboard")
st.caption("Explore car prices, brands, mileage and market trends.")

# Prepare numerical values
prices = pd.to_numeric(
    filtered_df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

mileages = pd.to_numeric(
    filtered_df["Mileage"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

# KPI Cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Cars", f"{len(filtered_df):,}")
c2.metric("Manufacturers", filtered_df["Manufacturer"].nunique())
c3.metric("Average Price", f"{prices.mean():,.0f}" if prices.notna().any() else "N/A")
c4.metric("Average Mileage", f"{mileages.mean():,.0f}" if mileages.notna().any() else "N/A")

# Charts
render_charts(filtered_df)
st.subheader("Data Cleaning Summary")

st.write("Total Records After Cleaning:", len(df))
st.write("Duplicate Records:", df.duplicated().sum())
st.write("Missing Values:", df.isnull().sum().sum())
# Dataset Table
st.subheader("🚘 Used Car Records")
st.dataframe(filtered_df, use_container_width=True)

st.caption(f"Showing {len(filtered_df):,} records")
