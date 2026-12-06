# Streamlit Sales Dashboard

## Project Description
This project develops an interactive Streamlit dashboard to analyze historical sales data. It displays sales performance through interactive charts, metrics, and filters.

## Objective
To visualize historical sales trends and understand revenue, product performance, and regional sales.

## Technologies Used
- Python
- Streamlit
- Pandas
- Matplotlib
- Pytest

## Dashboard Features
1. Total Revenue calculation.
2. Total Units Sold.
3. Total Sales Records.
4. Revenue Over Time line chart.
5. Revenue by Product bar chart.
6. Revenue by Region bar chart.
7. Interactive Region and Category filters.
8. Sales data table.
9. Download filtered sales data as CSV.

## Design Choices
- **Streamlit:** Selected to build an interactive dashboard using simple Python code.
- **Pandas:** Used for loading, cleaning, filtering, and analyzing sales data.
- **Line Chart:** Used to display revenue trends over time.
- **Bar Charts:** Used to compare product and regional revenue.
- **Sidebar Filters:** Allow users to explore selected regions and categories.
- **Input Validation:** Checks required columns, missing values, and invalid sales values.
- **Pytest:** Used to test data loading, revenue calculations, and input conditions.

## Dataset
The project uses 30 historical sales records with the following columns:
- Date
- Product
- Category
- Region
- Units_Sold
- Unit_Price

Revenue is calculated using:

Revenue = Units_Sold × Unit_Price

## Project Files
- app.py
- historical_sales.csv
- test_app.py
- README.md

## How to Run
Install the required libraries:

```bash
python -m pip install streamlit pandas matplotlib pytest