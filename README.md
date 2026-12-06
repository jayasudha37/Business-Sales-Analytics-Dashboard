# Business Sales & Profitability Intelligence Dashboard

## Project Overview
This project analyzes retail sales and profitability data to identify business performance trends, profitable products, loss-making products, and opportunities to improve profitability.

The project uses Python, SQL, and Power BI to transform raw sales data into actionable business insights.

## Tools & Technologies
- **Python:** Pandas, data cleaning, and exploratory data analysis
- **SQL:** SQLite and business queries
- **Power BI:** Interactive dashboards and data visualization
- **Dataset:** Sample Superstore retail sales data

## Project Workflow
1. Clean and prepare the sales data using Python.
2. Load the cleaned data into an SQLite database.
3. Use SQL queries to analyze sales, profit, categories, regions, and products.
4. Build Power BI dashboards to visualize business performance.
5. Identify opportunities to reduce losses and improve profitability.

## Key Business Metrics
| Metric | Result |
|---|---:|
| Total Sales | 2,326,534.35 |
| Total Profit | 292,296.81 |
| Profit Margin | 12.56% |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Total Products | 1,862 |

## Key Insights
- Technology achieved a profit margin of approximately 17.45%.
- Office Supplies achieved a profit margin of approximately 17.22%.
- Furniture had a comparatively low profit margin of approximately 2.61%.
- The West region had the highest regional profit margin at approximately 14.98%.
- Tables and Bookcases were among the loss-making product subcategories.
- Higher discounts were associated with lower profitability in the analyzed data.
- Texas recorded the largest state-level loss in the analysis.

## Power BI Dashboard Pages

### 1. Executive Dashboard
- Total Sales, Total Profit, Profit Margin, and Total Orders KPIs
- Monthly Sales and Profit trends
- Regional Sales and Profit comparison
- Category performance and profit margin analysis

### 2. Product Profitability Analysis
- Top 10 most profitable products
- Top 10 loss-making products
- Product-level opportunities to improve profitability

## Business Recommendations
- Review pricing and discount strategies for loss-making products.
- Investigate the low profitability of Furniture, especially Tables and Bookcases.
- Study successful regional and category performance to identify improvement opportunities.
- Monitor profit margins alongside sales to support better business decisions.

## Project Structure
```text
Business_Sales_Analytics/
├── data/
├── python/
├── sql/
├── powerbi/
│   └── Business_Sales_Analytics.pbix
└── README.md
```

## How to Use
1. Review the Python scripts for data preparation and analysis.
2. Explore the SQL scripts for business queries.
3. Open `powerbi/Business_Sales_Analytics.pbix` using Power BI Desktop.
4. Interact with the dashboard to explore sales and profitability.

## Conclusion
This project demonstrates how Python, SQL, and Power BI can be combined to analyze retail data, understand business performance, and support data-driven decisions.

*Note: Metrics and insights are based on the analyzed Superstore dataset. Results may vary if the source data or cleaning process changes.*