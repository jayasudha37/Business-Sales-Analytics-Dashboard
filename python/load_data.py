import pandas as pd

df = pd.read_excel("data/sample_-_superstore.xls")

print(df.head())
print(df.shape)

print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

loss_rows = df[df["Profit"] < 0]

print("Loss-making rows:", len(loss_rows))

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

profit_margin = (total_profit / total_sales) * 100

print("Profit Margin:", profit_margin)

total_orders = df["Order ID"].nunique()

print("Total Orders:", total_orders)

average_order_value = total_sales / total_orders

print("Average Order Value:", average_order_value)

category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()

print("\nSales and Profit by Category:")
print(category_analysis)

category_analysis["Profit Margin %"] = (
    category_analysis["Profit"] / category_analysis["Sales"]
) * 100

print("\nCategory Profitability:")
print(category_analysis)

subcategory_analysis = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()

print("\nSales and Profit by Sub-Category:")
print(subcategory_analysis)

subcategory_analysis["Profit Margin %"] = (
    subcategory_analysis["Profit"] / subcategory_analysis["Sales"]
) * 100

print("\nSub-Category Profitability:")
print(subcategory_analysis)

ranked_subcategory = subcategory_analysis.sort_values(
    by="Profit",
    ascending=False
)

print("\nRanked Sub-Category Profitability:")
print(ranked_subcategory)

region_analysis = df.groupby("Region")[["Sales", "Profit"]].sum()

print("\nSales and Profit by Region:")
print(region_analysis)

region_analysis["Profit Margin %"] = (
    region_analysis["Profit"] / region_analysis["Sales"]
) * 100

print("\nRegion Profitability:")
print(region_analysis)

discount_analysis = df.groupby("Discount")["Profit"].agg(
    ["count", "mean", "sum"]
)

print("\nDiscount vs Profit:")
print(discount_analysis)

discount_profit_correlation = df["Discount"].corr(df["Profit"])

print("\nDiscount vs Profit Correlation:")
print(discount_profit_correlation)

import matplotlib.pyplot as plt

plt.scatter(df["Discount"], df["Profit"])

plt.xlabel("Discount")
plt.ylabel("Profit")
plt.title("Discount vs Profit")

plt.show()


monthly_analysis = df.groupby(
    df["Order Date"].dt.to_period("M")
)[["Sales", "Profit"]].sum()

print("\nMonthly Sales and Profit:")
print(monthly_analysis)

month_labels = monthly_analysis.index.strftime("%b-%y")


plt.figure(figsize=(12, 6))

plt.plot(
    month_labels,
    monthly_analysis["Sales"],
    marker="o"
)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Trend")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# Combined Monthly Sales and Profit

fig, ax1 = plt.subplots(figsize=(12, 6))

ax1.plot(
    month_labels,
    monthly_analysis["Sales"],
    marker="o",
    color="blue",
    label="Sales"
)

ax1.set_xlabel("Month")
ax1.set_ylabel("Sales", color="blue")
ax1.tick_params(axis="x", rotation=45)
ax1.tick_params(axis="y", labelcolor="blue")

ax2 = ax1.twinx()

ax2.plot(
    month_labels,
    monthly_analysis["Profit"],
    marker="o",
    color="orange",
    label="Profit"
)

ax2.set_ylabel("Profit", color="orange")
ax2.tick_params(axis="y", labelcolor="orange")

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()

ax1.legend(
    lines1 + lines2,
    labels1 + labels2,
    loc="upper left"
)

plt.title("Monthly Sales and Profit Trend")

plt.tight_layout()
plt.show()


# Monthly Profit Trend

plt.figure(figsize=(12, 6))

plt.plot(
    month_labels,
    monthly_analysis["Profit"],
    marker="o"
)

plt.xlabel("Month")
plt.ylabel("Profit")
plt.title("Monthly Profit Trend")

plt.xticks(rotation=45)

plt.axhline(0, linestyle="--")

plt.tight_layout()
plt.show()


# Top 10 Products by Sales

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_products)


# Top 10 Products by Profit

top_profit_products = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Profit:")
print(top_profit_products)


# Top 10 Products by Profit - Chart

plt.figure(figsize=(12, 6))

top_profit_products.sort_values().plot(kind="barh")

plt.xlabel("Profit")
plt.ylabel("Product Name")
plt.title("Top 10 Products by Profit")

plt.tight_layout()
plt.show()


# Loss-Making Products

product_profit = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
)

loss_making_products = product_profit[product_profit < 0]

print("\nLoss-Making Products:")
print(loss_making_products)


# Top 10 Loss-Making Products

top_loss_products = loss_making_products.head(10)

print("\nTop 10 Loss-Making Products:")
print(top_loss_products)

plt.figure(figsize=(12, 6))

top_loss_products.sort_values().plot(kind="barh")

plt.xlabel("Profit")
plt.ylabel("Product Name")
plt.title("Top 10 Loss-Making Products")

plt.tight_layout()
plt.show()


# Compare Sales and Profit for Top 10 Sales Products

top_sales_comparison = df.groupby("Product Name")[["Sales", "Profit"]].sum()

top_sales_comparison = (
    top_sales_comparison
    .loc[top_products.index]
)

print("\nTop 10 Sales Products - Sales vs Profit:")
print(top_sales_comparison)


# Chart

top_sales_comparison.sort_values("Sales").plot(
    kind="barh",
    figsize=(12, 7)
)

plt.xlabel("Amount")
plt.ylabel("Product Name")
plt.title("Top 10 Products: Sales vs Profit")

plt.tight_layout()
plt.show()


# ==============================
# Customer Analysis
# ==============================

customer_analysis = df.groupby("Customer Name")[["Sales", "Profit"]].sum()


# Top 10 Customers by Sales

top_customers_sales = customer_analysis.sort_values(
    by="Sales",
    ascending=False
).head(10)

print("\nTop 10 Customers by Sales:")
print(top_customers_sales)


# Top 10 Customers by Profit

top_customers_profit = customer_analysis.sort_values(
    by="Profit",
    ascending=False
).head(10)

print("\nTop 10 Customers by Profit:")
print(top_customers_profit)


# Top 10 Customers by Sales Chart

plt.figure(figsize=(12, 6))

plt.bar(
    top_customers_sales.index,
    top_customers_sales["Sales"]
)

plt.xlabel("Customer Name")
plt.ylabel("Sales")
plt.title("Top 10 Customers by Sales")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()


# Top 10 Customers by Profit Chart

plt.figure(figsize=(12, 6))

plt.bar(
    top_customers_profit.index,
    top_customers_profit["Profit"]
)

plt.xlabel("Customer Name")
plt.ylabel("Profit")
plt.title("Top 10 Customers by Profit")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()


# ==============================
# Segment Analysis
# ==============================

segment_analysis = df.groupby("Segment")[["Sales", "Profit"]].sum()

segment_analysis["Profit Margin %"] = (
    segment_analysis["Profit"] / segment_analysis["Sales"]
) * 100

print("\nSegment Profitability:")
print(segment_analysis)


# Segment Sales vs Profit

segment_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(10, 6)
)

plt.xlabel("Customer Segment")
plt.ylabel("Amount")
plt.title("Sales vs Profit by Customer Segment")

plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


# ==========================================
# STEP 35: SHIP MODE ANALYSIS
# ==========================================

ship_mode_analysis = df.groupby("Ship Mode")[["Sales", "Profit"]].sum()

print("\nShip Mode Analysis:")
print(ship_mode_analysis)


# Calculate Profit Margin

ship_mode_analysis["Profit Margin %"] = (
    ship_mode_analysis["Profit"] /
    ship_mode_analysis["Sales"]
) * 100

print("\nShip Mode Profitability:")
print(ship_mode_analysis)


# Count orders for each Ship Mode

ship_mode_orders = df.groupby("Ship Mode")["Order ID"].nunique()

print("\nOrders by Ship Mode:")
print(ship_mode_orders)


# Calculate percentage of orders

ship_mode_percentage = (
    ship_mode_orders / ship_mode_orders.sum()
) * 100

print("\nShip Mode Order Percentage:")
print(ship_mode_percentage)


# Ship Mode Order Percentage Chart

plt.figure(figsize=(10, 6))

plt.bar(
    ship_mode_percentage.index,
    ship_mode_percentage.values
)

plt.xlabel("Ship Mode")
plt.ylabel("Order Percentage (%)")
plt.title("Order Percentage by Ship Mode")

plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


# ==========================================
# STEP 36: STATE-LEVEL ANALYSIS
# ==========================================

state_analysis = df.groupby("State/Province")[["Sales", "Profit"]].sum()

print("\nState-Level Sales and Profit:")
print(state_analysis)


# Profit Margin by State

state_analysis["Profit Margin %"] = (
    state_analysis["Profit"] /
    state_analysis["Sales"]
) * 100

print("\nState-Level Profitability:")
print(state_analysis)


# Top 10 States by Sales

top_states_sales = (
    state_analysis
    .sort_values("Sales", ascending=False)
    .head(10)
)

print("\nTop 10 States by Sales:")
print(top_states_sales)


# Top 10 States by Profit

top_states_profit = (
    state_analysis
    .sort_values("Profit", ascending=False)
    .head(10)
)

print("\nTop 10 States by Profit:")
print(top_states_profit)


# ==========================================
# STEP 37: TOP 10 STATES BY PROFIT
# WITH VALUE LABELS
# ==========================================

plt.figure(figsize=(12, 6))

states_profit = top_states_profit["Profit"].sort_values()

bars = plt.bar(
    states_profit.index,
    states_profit.values
)

plt.xlabel("State")
plt.ylabel("Profit")
plt.title("Top 10 States by Profit")

plt.xticks(rotation=45, ha="right")

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()


# ==========================================
# STEP 38: TOP 10 STATES BY SALES
# WITH VALUE LABELS
# ==========================================

plt.figure(figsize=(12, 6))

states_sales = top_states_sales["Sales"].sort_values()

bars = plt.bar(
    states_sales.index,
    states_sales.values
)

plt.xlabel("State")
plt.ylabel("Sales")
plt.title("Top 10 States by Sales")

plt.xticks(rotation=45, ha="right")

for bar in bars:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()


# ==========================================
# STEP 39: SALES VS PROFIT BY STATE
# ==========================================

state_sales_profit = state_analysis.loc[
    top_states_sales.index,
    ["Sales", "Profit"]
]

state_sales_profit = state_sales_profit.sort_values("Sales")

x = range(len(state_sales_profit))
width = 0.35

plt.figure(figsize=(12, 7))

plt.bar(
    [i - width / 2 for i in x],
    state_sales_profit["Sales"],
    width=width,
    label="Sales"
)

plt.bar(
    [i + width / 2 for i in x],
    state_sales_profit["Profit"],
    width=width,
    label="Profit"
)

plt.xlabel("State")
plt.ylabel("Amount")
plt.title("Top 10 States: Sales vs Profit")

plt.xticks(
    x,
    state_sales_profit.index,
    rotation=45,
    ha="right"
)

plt.axhline(0, linestyle="--")

plt.legend()

plt.tight_layout()
plt.show()


# ==========================================
# STEP 40: STATE SALES VS PROFIT
# WITH VALUE LABELS
# ==========================================

state_sales_profit = state_analysis.loc[
    top_states_sales.index,
    ["Sales", "Profit"]
]

state_sales_profit = state_sales_profit.sort_values("Sales")

x = range(len(state_sales_profit))
width = 0.35

plt.figure(figsize=(12, 7))

bars_sales = plt.bar(
    [i - width / 2 for i in x],
    state_sales_profit["Sales"],
    width=width,
    label="Sales"
)

bars_profit = plt.bar(
    [i + width / 2 for i in x],
    state_sales_profit["Profit"],
    width=width,
    label="Profit"
)

plt.xlabel("State")
plt.ylabel("Amount")
plt.title("Top 10 States: Sales vs Profit")

plt.xticks(
    x,
    state_sales_profit.index,
    rotation=45,
    ha="right"
)

plt.axhline(0, linestyle="--")

for bar in bars_sales:
    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:,.2f}",
        ha="center",
        va="bottom"
    )

for bar in bars_profit:
    value = bar.get_height()

    if value >= 0:
        va = "bottom"
        y_position = value
    else:
        va = "top"
        y_position = value

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        y_position,
        f"{value:,.2f}",
        ha="center",
        va=va
    )

plt.legend()

plt.tight_layout()
plt.show()


# ==========================================
# STEP 41: HIGH-SALES BUT LOSS-MAKING STATES
# ==========================================

# Find states with negative profit

loss_making_states = state_analysis[
    state_analysis["Profit"] < 0
]

# Sort by Sales from highest to lowest

loss_making_states = loss_making_states.sort_values(
    by="Sales",
    ascending=False
)

print("\n" + "=" * 50)
print("HIGH-SALES BUT LOSS-MAKING STATES")
print("=" * 50)

print(
    loss_making_states[
        ["Sales", "Profit", "Profit Margin %"]
    ])


# ==========================================
# STEP 41: HIGH-SALES BUT LOSS-MAKING STATES
# ==========================================

loss_making_states = state_analysis[
    state_analysis["Profit"] < 0
]

loss_making_states = loss_making_states.sort_values(
    "Sales",
    ascending=False
)

print("\nHIGH-SALES BUT LOSS-MAKING STATES:")
print(loss_making_states)


# ==========================================
# STEP 42: LOSS-MAKING STATE MARGINS
# ==========================================

loss_making_states["Loss Margin %"] = (
    loss_making_states["Profit"] /
    loss_making_states["Sales"]
) * 100

print("\nLOSS-MAKING STATES WITH LOSS MARGIN:")

print(
    loss_making_states[
        ["Sales", "Profit", "Loss Margin %"]
    ]
)


# ==========================================
# STEP 43: EXPORT LOSS-MAKING LOCATIONS
# ==========================================
output_file = "data/loss_making_states.csv"

loss_making_states.to_csv(
    output_file,
    index=True
)

print("\nLoss-making states saved successfully!")
print("File:", output_file)


# ==========================================
# STEP 44: WORST LOSS-MAKING STATES
# ==========================================

# State with highest total loss

worst_loss_state = loss_making_states["Profit"].idxmin()
worst_loss_value = loss_making_states["Profit"].min()

print("\n" + "=" * 50)
print("WORST LOSS-MAKING STATE")
print("=" * 50)

print("State:", worst_loss_state)
print("Loss:", worst_loss_value)


# State with worst loss percentage

worst_loss_margin_state = loss_making_states["Loss Margin %"].idxmin()
worst_loss_margin = loss_making_states["Loss Margin %"].min()

print("\nWORST LOSS MARGIN")
print("State:", worst_loss_margin_state)
print("Loss Margin:", worst_loss_margin)


# ==========================================
# STEP 45: FINAL EDA BUSINESS INSIGHTS
# ==========================================

print("\n" + "=" * 60)
print("FINAL BUSINESS INSIGHTS")
print("=" * 60)

print("\n1. OVERALL PERFORMANCE")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Profit Margin:", profit_margin)
print("Total Orders:", total_orders)
print("Average Order Value:", average_order_value)

print("\n2. CATEGORY INSIGHT")
print(category_analysis)

print("\n3. REGION INSIGHT")
print(region_analysis)

print("\n4. TOP PROFITABLE STATES")
print(top_states_profit)

print("\n5. LOSS-MAKING STATES")
print(loss_making_states)

print("\n6. BIGGEST LOSS STATE")
print("State:", worst_loss_state)
print("Loss:", worst_loss_value)

print("\n7. WORST LOSS MARGIN")
print("State:", worst_loss_margin_state)
print("Loss Margin:", worst_loss_margin)

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

# ==========================================
# SAVE CLEANED DATASET
# ==========================================

output_file = "data/cleaned_superstore.csv"

df.to_csv(output_file, index=False)

print("\n" + "=" * 50)
print("CLEANED DATASET SAVED SUCCESSFULLY")
print("=" * 50)

print("File:", output_file)