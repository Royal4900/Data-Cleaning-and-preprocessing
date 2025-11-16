"""
Script to generate a sample sales dataset for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate dates for the last 12 months
start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 12, 31)
dates = pd.date_range(start=start_date, end=end_date, freq='D')

# Generate sample data
n_records = 5000
# Add synthetic customer data (to simulate repeat customers and segments)
n_customers = 1000
customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, n_customers + 1)]
# create uneven customer frequencies so some customers purchase more often
cust_weights = np.random.exponential(scale=1.0, size=n_customers)
cust_weights = cust_weights / cust_weights.sum()

data = {
    'Date': np.random.choice(dates, n_records),
    'Customer_ID': np.random.choice(customer_ids, n_records, p=cust_weights),
    'Product': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones', 
                                 'Speaker', 'Tablet', 'Phone', 'Charger', 'Cable'], n_records),
    'Category': np.random.choice(['Electronics', 'Accessories', 'Devices'], n_records, 
                                  p=[0.4, 0.35, 0.25]),
    'Region': np.random.choice(['North', 'South', 'East', 'West', 'Central'], n_records),
    'Salesperson': np.random.choice(['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank'], n_records),
    'Quantity': np.random.poisson(3, n_records) + 1,  # At least 1 item
    'Unit_Price': np.random.uniform(10, 500, n_records),
    'Discount': np.random.choice([0, 0.05, 0.1, 0.15, 0.2], n_records, p=[0.5, 0.2, 0.15, 0.1, 0.05]),
    'Customer_Segment': np.random.choice(['Retail', 'SMB', 'Enterprise'], n_records, p=[0.7, 0.25, 0.05])
}

df = pd.DataFrame(data)

# Calculate total amount
df['Total_Amount'] = df['Quantity'] * df['Unit_Price'] * (1 - df['Discount'])

# Add some seasonality (higher sales in Nov-Dec)
df['Month'] = df['Date'].dt.month
df.loc[df['Month'].isin([11, 12]), 'Total_Amount'] *= np.random.uniform(1.2, 1.5, len(df[df['Month'].isin([11, 12])]))

# Round monetary values
df['Unit_Price'] = df['Unit_Price'].round(2)
df['Total_Amount'] = df['Total_Amount'].round(2)

# Reorder columns
df = df[['Date', 'Customer_ID', 'Customer_Segment', 'Product', 'Category', 'Region', 'Salesperson', 'Quantity', 
         'Unit_Price', 'Discount', 'Total_Amount']]

# Sort by date
df = df.sort_values('Date').reset_index(drop=True)

# Save to CSV
df.to_csv('sales_data.csv', index=False)
print(f"Dataset generated successfully with {len(df)} records!")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nDataset shape: {df.shape}")
print(f"\nBasic statistics:")
print(df.describe())

