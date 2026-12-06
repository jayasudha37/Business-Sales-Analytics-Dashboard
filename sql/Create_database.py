import sqlite3
import pandas as pd

# Read cleaned CSV
df = pd.read_csv("data/cleaned_superstore.csv")

# Connect to database
connection = sqlite3.connect("superstore.db")

# Create table automatically using CSV column names
df.to_sql(
    "superstore",
    connection,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")
print("Number of rows:", len(df))

# Close connection
connection.close()