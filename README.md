Customer Sales Analytics

An end-to-end data analytics project using Python, SQL, DuckDB, and Power BI to analyze retail sales data, identify business trends, and generate actionable insights.

Project Overview

This project analyzes the Online Retail II dataset to understand customer purchasing behavior, product performance, revenue trends, and country-wise sales performance.

The project follows a structured data analytics workflow, starting from raw data collection and cleaning to SQL analysis and interactive dashboard development.

Tech Stack

- Python – Data cleaning, preprocessing, feature engineering, and visualization
- Pandas – Data manipulation and analysis
- Matplotlib & Seaborn – Data visualization
- SQL – Business analysis and reporting
- DuckDB – Analytical database
- Power BI – Interactive dashboard development
- Git & GitHub – Version control and project hosting

Dataset

Dataset: Online Retail II

Source: UCI Machine Learning Repository

https://archive.ics.uci.edu/dataset/502/online+retail+ii

The dataset contains retail transaction records, including:

- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

Project Workflow

1. Data Collection

- Downloaded the Online Retail II dataset.
- Stored the raw Excel dataset in the project directory.

2. Data Cleaning

- Removed duplicate records.
- Handled missing product descriptions.
- Removed records with zero quantity and invalid prices.
- Preserved negative quantities for further transaction analysis.
- Standardized text columns.

3. Data Validation

- Checked dataset dimensions.
- Verified duplicate records.
- Checked missing values.
- Validated negative prices and quantities.
- Checked data types.

4. Feature Engineering

Created additional analytical columns:

- TotalSales
- Year
- Month
- MonthName
- Day
- DayName
- Hour
- RevenueCategory

5. SQL Analysis

Performed business analysis using DuckDB and SQL.

Basic Analysis

- Total records
- Total customers
- Total products
- Total countries

Product Analysis

- Top-selling products
- Top products by revenue
- Product transaction counts
- Negative quantity analysis

Customer Analysis

- Top customers by revenue
- Top customers by order count
- Repeat customer analysis

Revenue Analysis

- Total revenue
- Monthly revenue
- Daily revenue
- Hourly sales
- Average order value

Country Analysis

- Country-wise revenue
- Country-wise orders
- Country-wise customers
- Top 10 countries by revenue
- Country-wise average order value

6. Python Data Visualization

Created the following visualizations:

1. Monthly Revenue Trend
2. Top 10 Products by Revenue
3. Top 10 Customers by Revenue
4. Top 10 Countries by Revenue
5. Sales Revenue by Hour
6. Revenue Distribution

Key Business Insights

Based on the cleaned dataset and SQL analysis:

- Total processed records: 515,665
- Identified customers: 4,383
- Unique products: 4,275
- Countries represented: 40
- Total net revenue: £9,642,327.58
- Repeat customers: 3,116
- Repeat customer rate: 71.09%
- United Kingdom generated the highest revenue.
- November 2010 recorded the highest monthly revenue in the available period.
- The Netherlands had the highest country-wise average order value.

Note: The dataset contains negative quantity transactions and the revenue figures include their financial impact. December 2010 data is partial.

Power BI Dashboard

The interactive Power BI dashboard is currently under development.

Planned dashboard components:

- Total Revenue
- Total Orders
- Total Customers
- Total Products
- Monthly Revenue Trend
- Top 10 Products
- Top 10 Customers
- Country-wise Revenue
- Hourly Sales

Project Structure

Customer_Sales_Analytics/
│
├── data/
│   ├── raw/
│   │   └── online_retail_II.xlsx
│   │
│   └── cleaned/
│       ├── cleaned_sales.csv
│       └── feature_engineered_sales.csv
│
├── images/
│   ├── hourly_sales.png
│   ├── monthly_revenue.png
│   ├── revenue_distribution.png
│   ├── top_10_countries.png
|   ├── top_10_products.png 
│   └── top_10_customers.png
|
├── python/
│   ├── download_dataset.py
│   ├── data_exploration.py
│   ├── data_cleaning.py
│   ├── data_validation.py
│   ├── feature_engineering.py
│   ├── sql_analysis.py
│   └── data_visualization.py
│
├── sql/
│   ├── 01_basic_analysis.sql
│   ├── 02_product_analysis.sql
│   ├── 03_customer_analysis.sql
│   ├── 04_revenue_analysis.sql
│   └── 05_country_analysis.sql
│
├── monthly_revenue.png
├── top_10_products.png
├── top_10_customers.png
├── top_10_countries.png
├── hourly_sales.png
├── revenue_distribution.png
│
├── sales_analytics.duckdb
└── README.md

How to Run the Project

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd Customer_Sales_Analytics

Step 2: Install Dependencies

pip install pandas matplotlib seaborn duckdb openpyxl

Step 3: Download the Dataset

py python/download_dataset.py

Step 4: Run Data Processing

py python/data_exploration.py
py python/data_cleaning.py
py python/data_validation.py
py python/feature_engineering.py

Step 5: Run SQL Analysis

py python/sql_analysis.py

Step 6: Generate Visualizations

py python/data_visualization.py

Learning Outcomes

Through this project, I gained practical experience in:

- Real-world data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- SQL-based business analysis
- Analytical database management with DuckDB
- Feature engineering using Pandas
- Data visualization
- Business metrics and customer analysis
- Building end-to-end analytics workflows

Author

BCA Graduate | Aspiring Data Analyst / Data Engineer

GitHub: 

---

If you find this project useful, feel free to star the repository!