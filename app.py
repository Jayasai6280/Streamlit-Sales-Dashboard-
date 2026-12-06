import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Historical Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Historical Sales Analysis Dashboard")
st.write("Interactive dashboard for analyzing historical sales data.")

@st.cache_data
def load_data():
    data = pd.read_csv("historical_sales.csv")

    required_columns = [
        "Date", "Product", "Category",
        "Region", "Units_Sold", "Unit_Price"
    ]

    if data.empty:
        raise ValueError("The sales dataset is empty.")

    if not all(col in data.columns for col in required_columns):
        raise ValueError("Required columns are missing.")

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Units_Sold"] = pd.to_numeric(
        data["Units_Sold"], errors="coerce"
    )
    data["Unit_Price"] = pd.to_numeric(
        data["Unit_Price"], errors="coerce"
    )

    if data[required_columns].isnull().any().any():
        raise ValueError("Dataset contains missing or invalid values.")

    if (data["Units_Sold"] < 0).any() or (data["Unit_Price"] < 0).any():
        raise ValueError("Sales values cannot be negative.")

    data["Revenue"] = data["Units_Sold"] * data["Unit_Price"]

    return data


try:
    df = load_data()

    st.sidebar.header("Dashboard Filters")

    regions = st.sidebar.multiselect(
        "Select Region",
        options=sorted(df["Region"].unique()),
        default=sorted(df["Region"].unique())
    )

    categories = st.sidebar.multiselect(
        "Select Category",
        options=sorted(df["Category"].unique()),
        default=sorted(df["Category"].unique())
    )

    filtered_df = df[
        df["Region"].isin(regions) &
        df["Category"].isin(categories)
    ]

    if filtered_df.empty:
        st.warning("No sales records match the selected filters.")
    else:
        total_revenue = filtered_df["Revenue"].sum()
        total_units = filtered_df["Units_Sold"].sum()
        total_orders = len(filtered_df)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
        col2.metric("Total Units Sold", f"{total_units:,}")
        col3.metric("Total Sales Records", total_orders)

        st.subheader("Revenue Over Time")

        daily_sales = (
            filtered_df.groupby("Date")["Revenue"]
            .sum()
            .reset_index()
        )

        st.line_chart(
            daily_sales,
            x="Date",
            y="Revenue"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Revenue by Product")
            product_sales = (
                filtered_df.groupby("Product")["Revenue"]
                .sum()
                .sort_values(ascending=False)
            )
            st.bar_chart(product_sales)

        with col2:
            st.subheader("Revenue by Region")
            region_sales = (
                filtered_df.groupby("Region")["Revenue"]
                .sum()
            )
            st.bar_chart(region_sales)

        st.subheader("Sales Data Table")
        st.dataframe(filtered_df, use_container_width=True)

        csv_data = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Filtered Sales Data",
            data=csv_data,
            file_name="filtered_sales.csv",
            mime="text/csv"
        )

except (FileNotFoundError, ValueError) as error:
    st.error(f"Unable to load sales data: {error}")