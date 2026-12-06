# 📊 Business Sales & Profitability Intelligence Dashboard

## 🚀 Project Overview

The **Business Sales & Profitability Intelligence Dashboard** is an end-to-end Business Analytics project that analyzes retail sales data to identify business performance trends, profitable products, loss-making products, and opportunities to improve profitability.

This project combines **Python, SQL, and Power BI** to transform raw retail sales data into meaningful business insights and support data-driven decision-making.

## 🛠️ Tools & Technologies

- **Python:** Pandas, Data Cleaning, Exploratory Data Analysis (EDA)
- **SQL:** SQLite, Business Data Analysis, SQL Queries
- **Power BI:** Interactive Dashboards, Data Visualization, KPI Analysis
- **Dataset:** Sample Superstore Retail Sales Dataset
- **Version Control:** Git & GitHub

## 🎯 Project Objectives

- Analyze overall sales and profitability.
- Identify high-performing and loss-making products.
- Compare business performance across regions and categories.
- Understand the relationship between discounts and profitability.
- Provide actionable business recommendations.

## 🔄 Project Workflow

1. Import and clean raw retail sales data using Python.
2. Perform exploratory data analysis to understand business patterns.
3. Load cleaned data into an SQLite database.
4. Execute SQL queries to analyze sales, profit, categories, regions, and products.
5. Develop interactive Power BI dashboards.
6. Generate business insights and recommendations.

## 📈 Key Business Metrics

| Business Metric | Result |
|---|---:|
| Total Sales | 2,326,534.35 |
| Total Profit | 292,296.81 |
| Profit Margin | 12.56% |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Total Products | 1,862 |

## 💡 Key Business Insights

- **Technology** achieved the highest category profit margin of approximately 17.45%.
- **Office Supplies** achieved a profit margin of approximately 17.22%.
- **Furniture** had a comparatively low profit margin of approximately 2.61%.
- **West Region** recorded the highest regional profit margin at approximately 14.98%.
- **Tables and Bookcases** were among the loss-making product subcategories.
- Higher discounts were associated with lower profitability in the analyzed dataset.
- **Texas** recorded the largest state-level loss.

## 📊 Power BI Dashboard

### 1. Executive Dashboard

Provides an overview of business performance through:

- Total Sales, Total Profit, Profit Margin, and Total Orders KPIs.
- Monthly Sales and Profit Trends.
- Regional Sales and Profit Comparison.
- Category-wise Sales and Profitability Analysis.

![Executive Dashboard](Screenshots/Executive_Dashboard.png)

### 2. Product Profitability Analysis

Focuses on product-level performance through:

- Top 10 Most Profitable Products.
- Top 10 Loss-Making Products.
- Identification of product-level profitability improvement opportunities.

![Product Analysis Dashboard](Screenshots/Product_Analysis.png)

## 📌 Business Recommendations

1. Review pricing and discount strategies for loss-making products.
2. Investigate low profitability in Furniture, especially Tables and Bookcases.
3. Study successful regional and category performance to identify improvement opportunities.
4. Monitor profit margins alongside sales to support better business decisions.

## 📁 Project Structure

```text
Business_Sales_Analytics/
│
├── data/
│   ├── sample_-_superstore.xls
│   ├── cleaned_superstore.csv
│   └── loss_making_states.csv
│
├── python/
│   └── load_data.py
│
├── sql/
│   ├── Create_database.py
│   ├── verify_data.py
│   └── superstore.db
│
├── powerbi/
│   └── Business_Sales_Analytics.pbix
│
├── Screenshots/
│   ├── Executive_Dashboard.png
│   └── Product_Analysis.png
│
├── README.md
└── .gitignore
```

## ▶️ How to Run the Project

### Prerequisites

- Python installed
- Power BI Desktop
- Git

### Step 1: Install Required Libraries

```bash
python -m pip install pandas openpyxl xlrd
```

### Step 2: Run Python Data Analysis

```bash
python python/load_data.py
```

### Step 3: Create the SQL Database

```bash
python sql/Create_database.py
```

### Step 4: Verify Business Metrics

```bash
python sql/verify_data.py
```

### Step 5: Open Power BI Dashboard

Open:

`powerbi/Business_Sales_Analytics.pbix`

Use Power BI Desktop to explore the interactive reports.

**Note:** The original dataset and generated database are excluded from this GitHub repository through `.gitignore`. You need the source dataset in the `data` folder to execute the complete Python and SQL workflow.

## 🏆 Skills Demonstrated

- Python Programming
- Data Cleaning and Transformation
- Exploratory Data Analysis (EDA)
- SQL and Database Management
- Business Intelligence
- Power BI Dashboard Development
- Data Visualization
- Business Analysis
- Git and GitHub

## 📝 Conclusion

This project demonstrates an end-to-end Business Analytics workflow using Python, SQL, and Power BI.

It converts retail sales data into meaningful insights, identifies profitability challenges, and provides actionable recommendations to support business decision-making.

---

**Project Domain:** Business Analytics | Retail Analytics | Profitability Analysis

**Developed using:** Python | SQL | Power BI