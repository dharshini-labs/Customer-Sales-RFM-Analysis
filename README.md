# Customer Sales and RFM Analysis

## Project Overview
This project analyzes online retail transaction data to understand sales trends and customer purchasing behavior. It uses Python for data cleaning, exploratory data analysis, visualization, and RFM-based customer segmentation.

The analysis identifies valuable, loyal, regular, and at-risk customers to help businesses make data-driven marketing and customer-retention decisions.

## Objectives
- Clean and prepare retail transaction data.
- Analyze sales trends over time.
- Identify top-performing products and countries.
- Segment customers using Recency, Frequency, and Monetary (RFM) analysis.
- Compare revenue and purchasing behavior across customer segments.

## Dataset
The project uses the **Online Retail** dataset, which contains transaction records from an online retail business.

Key fields include:
- Invoice number
- Product description
- Quantity
- Invoice date
- Unit price
- Customer ID
- Country

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure
```text
Customer-Churn-Sales-Analysis/
├── data/
│   └── Online Retail.xlsx
├── outputs/
│   ├── cleaned_sales_data.csv
│   └── [generated charts and analysis outputs]
├── main.py
├── rfm analysis.py
├── requirements.txt
└── README.md
```

## Analysis Performed

### 1. Data Cleaning
- Removed duplicate and invalid transaction records.
- Handled missing values.
- Excluded cancelled invoices and invalid quantities or prices.
- Calculated revenue from quantity and unit price.
- Prepared date-related fields for sales analysis.

### 2. Sales Analysis
- Examined monthly revenue trends.
- Compared revenue across countries.
- Identified top products by sales.

### 3. RFM Customer Segmentation
Customers were analyzed using:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How often a customer placed orders.
- **Monetary:** How much a customer spent.

Customers were assigned RFM scores and grouped into four segments:
- Loyal Customers
- High Value Customers
- Regular Customers
- At Risk Customers

## Key Findings
- The cleaned dataset contains **524,878 transaction records** and **4,338 unique customers**.
- The United Kingdom generated the highest revenue among the countries analyzed.
- Loyal Customers contributed the largest share of customer revenue.
- High Value Customers also generated substantial revenue, despite being fewer in number than Loyal Customers.
- At Risk Customers had higher average spending than Regular Customers, suggesting an opportunity for targeted re-engagement campaigns.

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

   ```bash
   pip install -r requirements.txt
   ```

3. Place the dataset in the `data/` folder.
4. Run the sales analysis:

   ```bash
   python main.py
   ```

5. Run the RFM customer analysis:

   ```bash
   python "rfm analysis.py"
   ```

Generated analysis files and charts are saved in the project’s output locations.

## Conclusion
This project demonstrates how data cleaning, sales analysis, visualization, and RFM segmentation can be used to understand retail performance and customer behavior. The findings can support customer-retention strategies and more targeted marketing decisions.