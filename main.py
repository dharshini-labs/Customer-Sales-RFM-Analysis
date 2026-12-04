import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Online Retail.xlsx"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
df = pd.read_excel(DATA_PATH)
print("\n--- ORIGINAL DATASET ---")
print("Total rows:", len(df))
df = df.drop_duplicates()
df = df.dropna(subset=["Description"])
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
print("\n--- CLEANED DATASET ---")
print("Total rows:", len(df))
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.strftime("%B")
df["Day"] = df["InvoiceDate"].dt.day
df["Hour"] = df["InvoiceDate"].dt.hour
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)
cleaned_file = OUTPUT_DIR / "cleaned_sales_data.csv"
df.to_csv(cleaned_file, index=False)
print("\nCleaned dataset saved successfully!")
print("\n--- FIRST FIVE CLEANED ROWS ---")
print(df.head())
print("\n--- FINAL DATASET SHAPE ---")
print(df.shape)
print("\n--- TOTAL REVENUE ---")
print(round(df["Revenue"].sum(), 2))
print("\n--- TOTAL CUSTOMERS ---")
print(df["CustomerID"].nunique())
print("\n--- MONTHLY REVENUE ---")
monthly_revenue = df.groupby("YearMonth")["Revenue"].sum()
print(monthly_revenue)
print("\n--- TOP 5 COUNTRIES BY REVENUE ---")
country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)
print(country_revenue.head())
print("\nProject 03 data preparation completed!")
monthly_revenue = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
    .reset_index()
)
monthly_revenue["YearMonth"] = pd.to_datetime(
    monthly_revenue["YearMonth"]
)
plt.figure(figsize=(12, 6))
sns.lineplot(
    data=monthly_revenue,
    x="YearMonth",
    y="Revenue",
    marker="o",
    color="royalblue"
)
plt.title(
    "Monthly Revenue Trend (2010–2011)",
    fontsize=16
)
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
chart_path = OUTPUT_DIR / "monthly_sales_trend.png"
plt.savefig(chart_path, dpi=300)
plt.show()
print("\nMonthly sales trend chart saved successfully!")
country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
plt.figure(figsize=(12, 6))
sns.barplot(
    data=country_revenue,
    x="Revenue",
    y="Country",
    color="steelblue"
)
plt.title("Top 10 Countries by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "country_revenue.png",
    dpi=300
)
plt.show()
product_revenue = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
plt.figure(figsize=(12, 7))
sns.barplot(
    data=product_revenue,
    x="Revenue",
    y="Description",
    color="seagreen"
)
plt.title("Top 10 Products by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "top_10_products.png",
    dpi=300
)
plt.show()
print("\nCountry-wise and product analysis completed!")