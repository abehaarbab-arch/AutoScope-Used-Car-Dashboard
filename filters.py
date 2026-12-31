import streamlit as st
import pandas as pd


def apply_filters(df):

    filtered = df.copy()

    def reset_filters():
        keys = [
            "year_range",
            "manufacturer",
            "price_range",
            "fuel_types",
            "model_search"
        ]
        for key in keys:
            st.session_state.pop(key, None)

    st.sidebar.title("Dashboard Filters")

    # 1. Production Year
    years = pd.to_numeric(df["Prod. year"], errors="coerce").dropna()

    if not years.empty and years.min() < years.max():
        year_range = st.sidebar.slider(
            "Production Year",
            int(years.min()),
            int(years.max()),
            (int(years.min()), int(years.max())),
            key="year_range"
        )

        filtered = filtered[
            pd.to_numeric(filtered["Prod. year"], errors="coerce")
            .between(year_range[0], year_range[1])
        ]

    # 2. Manufacturer
    manufacturers = sorted(df["Manufacturer"].dropna().unique())

    selected_manufacturer = st.sidebar.selectbox(
        "Manufacturer",
        ["All"] + manufacturers,
        key="manufacturer"
    )

    if selected_manufacturer != "All":
        filtered = filtered[
            filtered["Manufacturer"] == selected_manufacturer
        ]

    # 3. Price Range
    all_prices = pd.to_numeric(
        df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
        errors="coerce"
    ).dropna()

    if not all_prices.empty and all_prices.min() < all_prices.max():

        price_range = st.sidebar.slider(
            "Price Range",
            float(all_prices.min()),
            float(all_prices.max()),
            (float(all_prices.min()), float(all_prices.max())),
            key="price_range"
        )

        numeric_prices = pd.to_numeric(
            filtered["Price"].astype(str).str.replace(
                r"[^0-9.]", "", regex=True
            ),
            errors="coerce"
        )

        filtered = filtered[
            numeric_prices.between(price_range[0], price_range[1])
        ]

    # 4. Fuel Type
    fuels = sorted(df["Fuel type"].dropna().unique())

    selected_fuels = st.sidebar.multiselect(
        "Fuel Type",
        fuels,
        default=fuels,
        key="fuel_types"
    )

    filtered = filtered[
        filtered["Fuel type"].isin(selected_fuels)
    ]

    # 5. Search Model
    search = st.sidebar.text_input(
        "Search Car Model",
        key="model_search"
    )

    if search:
        filtered = filtered[
            filtered["Model"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

    # 6. Reset Button
    st.sidebar.button(
        "Reset All Filters",
        on_click=reset_filters
    )

    return filtered