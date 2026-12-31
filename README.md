# AutoScope – Used Car Market Analysis Dashboard

## 1. Project Introduction
AutoScope is a data analysis dashboard for exploring the used car market. It helps users understand car prices, manufacturers, mileage, fuel types, and production years.

## 2. Dataset Information
- **Dataset Name:** Car Dealership Dataset
- **Source:** Hugging Face
- **File Name:** train_v20240109.csv
- **Records:** Approximately 15,389 rows
- **Columns:** 11
- **License:** Apache License 2.0

Dataset Link: https://huggingface.co/datasets/cs-uche/car_dealership

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## 4. Data Cleaning
The following cleaning steps were performed:
- Removed duplicate records.
- Filled missing categorical values with "Unknown".
- Converted numerical columns into numeric format.
- Filled missing numerical values using the median.
- Removed records with missing important values.
- Reset the dataset index.

## 5. Dashboard Features
AutoScope includes six interactive filters:
1. Production Year
2. Manufacturer
3. Price Range
4. Fuel Type
5. Search Car Model
6. Reset All Filters

All filters update the dashboard data and charts.

## 6. Visualizations
The dashboard includes ten charts:
1. Pie Chart
2. Histogram
3. Line Chart
4. Bar Chart
5. Scatter Plot
6. Box Plot
7. Heatmap
8. Area Chart
9. Count Plot
10. Violin Plot

## 7. Installation
Install the required libraries:

```bash
py -m pip install pandas numpy matplotlib seaborn streamlit
```

## 8. How to Run the Project
Open the project folder in VS Code and run:

```bash
py -m streamlit run app.py
```

The dashboard will open in your web browser.

## 9. Project Conclusion
AutoScope provides an interactive way to explore used car data. It helps users understand price patterns, compare manufacturers, and study relationships between car features.