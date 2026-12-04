import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "outputs" / "cleaned_sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
df = pd.read_csv(DATA_PATH, low_memory=False)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
print("\n--- DATASET LOADED ---")
print("Total records:", len(df))
df = df.dropna(subset=["CustomerID"])
df["CustomerID"] = df["CustomerID"].astype(int)
print("\n--- CUSTOMER DATA ---")
print("Unique customers:", df["CustomerID"].nunique())
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)
rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
)
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)
def segment_customer(row):
    if row["M_Score"] == 4 and row["R_Score"] <= 2:
        return "High Value Customers"
    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Loyal Customers"
    elif row["R_Score"] >= 3 and row["M_Score"] >= 3:
        return "High Value Customers"
    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk Customers"
    else:
        return "Regular Customers"
rfm["Segment"] = rfm.apply(segment_customer, axis=1)
print("\n--- RFM ANALYSIS RESULTS ---")
print(rfm.head(10))
print("\n--- CUSTOMER SEGMENT COUNTS ---")
print(rfm["Segment"].value_counts())
print("\n--- TOP 10 CUSTOMERS BY REVENUE ---")
print(
    rfm.sort_values("Monetary", ascending=False)
    .head(10)
)
rfm.to_csv(
    OUTPUT_DIR / "customer_rfm_analysis.csv"
)
print("\nRFM analysis completed successfully!")
import matplotlib.pyplot as plt
import seaborn as sns
segment_counts = (
    rfm["Segment"]
    .value_counts()
    .reset_index()
)
segment_counts.columns = ["Segment", "Customers"]
plt.figure(figsize=(10, 6))
sns.barplot(
    data=segment_counts,
    x="Segment",
    y="Customers",
    hue="Segment",
    palette="viridis",
    legend=False
)
plt.title(
    "Customer Segmentation Using RFM Analysis",
    fontsize=15
)
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "customer_segmentation.png",
    dpi=300
)
plt.show()
print("\nCustomer segmentation chart saved successfully!")
customer_data = df.groupby("CustomerID").agg(
    TotalRevenue=("Revenue", "sum"),
    TotalOrders=("InvoiceNo", "nunique")
)
customer_data = customer_data.join(rfm["Segment"])
segment_summary = customer_data.groupby("Segment").agg(
    Customers=("TotalRevenue", "count"),
    TotalRevenue=("TotalRevenue", "sum"),
    AverageSpending=("TotalRevenue", "mean"),
    AverageOrders=("TotalOrders", "mean")
).reset_index()
segment_summary = segment_summary.sort_values(
    "TotalRevenue",
    ascending=False
)
print("\n--- REVENUE BY CUSTOMER SEGMENT ---")
print(segment_summary.round(2))
segment_summary.to_csv(
    OUTPUT_DIR / "customer_segment_summary.csv",
    index=False
)
plt.figure(figsize=(10, 6))
sns.barplot(
    data=segment_summary,
    x="Segment",
    y="TotalRevenue",
    hue="Segment",
    palette="mako",
    legend=False
)
plt.title("Revenue by Customer Segment", fontsize=15)
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue (£)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "segment_revenue.png",
    dpi=300
)
plt.show()
print("\nSegment revenue analysis completed!")