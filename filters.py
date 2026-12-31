
import streamlit as st
import pandas as pd


def apply_filters(df):

    filtered = df.copy()

    years = pd.to_numeric(df["Prod. year"], errors="coerce").dropna()

    all_prices = pd.to_numeric(
        df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
        errors="coerce"
    ).dropna()

    manufacturers = sorted(df["Manufacturer"].dropna().unique())
    fuels = sorted(df["Fuel type"].dropna().unique())

    def reset_filters():
        if not years.empty:
            st.session_state["year_range"] = (
                int(years.min()), int(years.max())
            )

        if not all_prices.empty:
            st.session_state["price_range"] = (
                float(all_prices.min()), float(all_prices.max())
            )

        st.session_state["manufacturer"] = "All"
        st.session_state["fuel_types"] = fuels.copy()
        st.session_state["model_search"] = ""

    st.sidebar.title("Dashboard Filters")
    
    # 1. Production Year
    if not years.empty and years.min() < years.max():

        year_range = st.sidebar.slider(
            "Production Year",
            min_value=int(years.min()),
            max_value=int(years.max()),
            value=(int(years.min()), int(years.max())),
            key="year_range"
        )

        filtered = filtered[
            pd.to_numeric(
                filtered["Prod. year"], errors="coerce"
            ).between(year_range[0], year_range[1])
        ]
    # 2. Manufacturer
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
       # 3. Price Range
    if not all_prices.empty and all_prices.min() < all_prices.max():

        price_range = st.sidebar.slider(
            "Price Range",
            min_value=float(all_prices.min()),
            max_value=float(all_prices.max()),
            value=(
                float(all_prices.min()),
                float(all_prices.max())
            ),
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
    selected_fuels = st.sidebar.multiselect(
        "Fuel Type",
        fuels,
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
