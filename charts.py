
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

sns.set_theme(style="whitegrid")

def find_column(df, name):
    for col in df.columns:
        if re.sub(r'[^a-z0-9]', '', col.lower()) == name:
            return col
    return None

def numeric_data(series):
    return pd.to_numeric(
        series.astype(str).str.replace(r'[^0-9.]', '', regex=True),
        errors='coerce'
    )

def render_charts(df):

    price = find_column(df, "price")
    year = find_column(df, "prodyear")
    mileage = find_column(df, "mileage")
    manufacturer = find_column(df, "manufacturer")
    fuel = find_column(df, "fueltype")
    category = find_column(df, "category")
    gearbox = find_column(df, "gearboxtype")

    data = df.copy()

    if price:
        data["Price_Num"] = numeric_data(data[price])
    if year:
        data["Year_Num"] = numeric_data(data[year])
    if mileage:
        data["Mileage_Num"] = numeric_data(data[mileage])

    st.header("📊 Market Analysis")

    # 1. Pie Chart
    if fuel:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("1. Cars by Fuel Type")

            fuel_counts = data[fuel].dropna().value_counts()

            if not fuel_counts.empty:
                fig, ax = plt.subplots()
                fuel_counts.head(8).plot.pie(
                    autopct="%1.1f%%", ax=ax
                )
                ax.set_ylabel("")
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("No fuel type data available.")
            
            )
            ax.set_ylabel("")
            st.pyplot(fig)
            plt.close(fig)

    # 2. Histogram
    if price:
        with c2:
            st.subheader("2. Price Distribution")
            fig, ax = plt.subplots()
            sns.histplot(data["Price_Num"].dropna(), bins=30, ax=ax)
            ax.set_xlabel("Car Price")
            st.pyplot(fig)
            plt.close(fig)

    # 3. Line Chart
    if year and price:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("3. Average Price by Year")
            trend = data.groupby("Year_Num")["Price_Num"].mean().dropna()
            fig, ax = plt.subplots()
            ax.plot(trend.index, trend.values, marker="o")
            ax.set_xlabel("Production Year")
            ax.set_ylabel("Average Price")
            st.pyplot(fig)
            plt.close(fig)

    # 4. Bar Chart
    if manufacturer:
        with c2:
            st.subheader("4. Cars by Manufacturer")
            counts = data[manufacturer].value_counts().head(10)
            fig, ax = plt.subplots()
            sns.barplot(x=counts.values, y=counts.index, ax=ax)
            ax.set_xlabel("Number of Cars")
            st.pyplot(fig)
            plt.close(fig)

    # 5. Scatter Plot
    if mileage and price:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("5. Mileage vs Price")
            sample = data[["Mileage_Num", "Price_Num"]].dropna().sample(
                min(2000, len(data[["Mileage_Num", "Price_Num"]].dropna())),
                random_state=42
            )
            fig, ax = plt.subplots()
            sns.scatterplot(
                data=sample, x="Mileage_Num", y="Price_Num", ax=ax
            )
            st.pyplot(fig)
            plt.close(fig)

    # 6. Box Plot
    if category and price:
        with c2:
            st.subheader("6. Price by Car Category")
            fig, ax = plt.subplots()
            sns.boxplot(
                data=data, x=category, y="Price_Num", ax=ax
            )
            ax.tick_params(axis="x", rotation=45)
            st.pyplot(fig)
            plt.close(fig)

    # 7. Heatmap
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("7. Numerical Correlation")
        numeric = data.select_dtypes(include="number")
        if len(numeric.columns) >= 2:
            fig, ax = plt.subplots()
            sns.heatmap(numeric.corr(), annot=True, cmap="Blues", ax=ax)
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("Not enough numerical columns for heatmap.")

    # 8. Area Chart
    with c2:
        st.subheader("8. Cars by Production Year")
        if year:
            yearly = data["Year_Num"].value_counts().sort_index()
            fig, ax = plt.subplots()
            ax.fill_between(yearly.index, yearly.values, alpha=0.4)
            ax.plot(yearly.index, yearly.values)
            ax.set_xlabel("Production Year")
            ax.set_ylabel("Number of Cars")
            st.pyplot(fig)
            plt.close(fig)

    # 9. Count Plot
    if gearbox:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("9. Cars by Gearbox Type")
            fig, ax = plt.subplots()
            sns.countplot(data=data, y=gearbox, ax=ax)
            st.pyplot(fig)
            plt.close(fig)

    # 10. Violin Plot
    if fuel and price:
        with c2:
            st.subheader("10. Price by Fuel Type")
            sample = data[[fuel, "Price_Num"]].dropna().sample(
                min(2500, len(data[[fuel, "Price_Num"]].dropna())),
                random_state=42
            )
            fig, ax = plt.subplots()
            sns.violinplot(
                data=sample, x=fuel, y="Price_Num", ax=ax
            )
            ax.tick_params(axis="x", rotation=30)
            st.pyplot(fig)
            plt.close(fig)
