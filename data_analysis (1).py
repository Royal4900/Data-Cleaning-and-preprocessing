"""
Comprehensive Sales Data Analysis
This script performs exploratory data analysis, generates visualizations,
and provides insights on sales performance.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')
# For forecasting example
try:
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
except Exception:
    ExponentialSmoothing = None

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
sns.set_palette("husl")

# Load the dataset
print("Loading dataset...")
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

print(f"\nDataset loaded successfully!")
print(f"Shape: {df.shape}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nDataset Info:")
print(df.info())
print(f"\nBasic Statistics:")
print(df.describe())

# Data Quality Check
print("\n" + "="*60)
print("DATA QUALITY CHECK")
print("="*60)
print(f"Missing values:\n{df.isnull().sum()}")
print(f"\nDuplicate rows: {df.duplicated().sum()}")

# Create output directory for visualizations
import os
if not os.path.exists('output'):
    os.makedirs('output')

# ============================================
# EXPLORATORY DATA ANALYSIS
# ============================================

# 1. Sales Over Time
print("\n" + "="*60)
print("ANALYSIS: Sales Trends Over Time")
print("="*60)

df['Year_Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('Year_Month')['Total_Amount'].sum().reset_index()
monthly_sales['Year_Month'] = monthly_sales['Year_Month'].astype(str)

plt.figure(figsize=(14, 6))
plt.plot(monthly_sales['Year_Month'], monthly_sales['Total_Amount'], marker='o', linewidth=2, markersize=8)
plt.title('Monthly Sales Trend (2023)', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('output/monthly_sales_trend.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/monthly_sales_trend.png")
plt.close()

# ----- Forecasting Example (short-term) -----
if ExponentialSmoothing is not None:
    try:
        print("\n=== FORECAST: Short-term (3 months) using Holt-Winters ===")
        # Prepare time-series (datetime index)
        ts = monthly_sales.copy()
        ts['ds'] = pd.to_datetime(ts['Year_Month'] + '-01')
        ts = ts.set_index('ds')
        ts_series = ts['Total_Amount']

        # Fit multiplicative seasonality model (monthly seasonality = 12)
        model = ExponentialSmoothing(ts_series, seasonal='mul', seasonal_periods=12)
        model_fit = model.fit(optimized=True)
        forecast_periods = 3
        forecast = model_fit.forecast(forecast_periods)

        # Build forecast dataframe with friendly labels
        forecast_index = pd.date_range(start=ts_series.index.max() + pd.offsets.MonthBegin(1), periods=forecast_periods, freq='MS')
        forecast_df = pd.DataFrame({'Year_Month': forecast_index.strftime('%Y-%m'), 'Forecast': forecast.values})

        # Plot history + forecast
        plt.figure(figsize=(14, 6))
        plt.plot(ts_series.index.strftime('%Y-%m'), ts_series.values, marker='o', label='Historical')
        plt.plot(list(ts_series.index.strftime('%Y-%m')) + list(forecast_df['Year_Month']),
                 list(ts_series.values) + list(forecast_df['Forecast']), linestyle='--', marker='o', color='red', label='Forecast')
        plt.title('Monthly Sales: Historical + 3-Month Forecast', fontsize=16, fontweight='bold')
        plt.xlabel('Month')
        plt.ylabel('Total Sales ($)')
        plt.xticks(rotation=45, ha='right')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('output/sales_forecast.png', dpi=300, bbox_inches='tight')
        print('[OK] Saved: output/sales_forecast.png')
        plt.close()

        # Append forecast to analysis summary file
        with open('output/analysis_summary.txt', 'a') as f:
            f.write('\n\n3-MONTH FORECAST (Holt-Winters):\n')
            for ym, val in zip(forecast_df['Year_Month'], forecast_df['Forecast']):
                f.write(f"{ym}: ${val:,.2f}\n")
    except Exception as e:
        print('Forecasting step failed:', e)
else:
    print('statsmodels not available — skipping forecasting example. Install statsmodels to enable this feature.')

# 2. Sales by Product
print("\n" + "="*60)
print("ANALYSIS: Sales by Product")
print("="*60)
product_sales = df.groupby('Product')['Total_Amount'].sum().sort_values(ascending=False)
print(product_sales)

plt.figure(figsize=(12, 6))
product_sales.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Product', fontsize=16, fontweight='bold')
plt.xlabel('Product', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/sales_by_product.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/sales_by_product.png")
plt.close()

# 3. Sales by Category
print("\n" + "="*60)
print("ANALYSIS: Sales by Category")
print("="*60)
category_sales = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
print(category_sales)

plt.figure(figsize=(10, 6))
colors = sns.color_palette("husl", len(category_sales))
plt.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', 
        startangle=90, colors=colors)
plt.title('Sales Distribution by Category', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('output/sales_by_category_pie.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/sales_by_category_pie.png")
plt.close()

# 4. Sales by Region
print("\n" + "="*60)
print("ANALYSIS: Sales by Region")
print("="*60)
region_sales = df.groupby('Region')['Total_Amount'].sum().sort_values(ascending=False)
print(region_sales)

plt.figure(figsize=(10, 6))
region_sales.plot(kind='barh', color='teal')
plt.title('Total Sales by Region', fontsize=16, fontweight='bold')
plt.xlabel('Total Sales ($)', fontsize=12)
plt.ylabel('Region', fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('output/sales_by_region.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/sales_by_region.png")
plt.close()

# 5. Top Salespersons
print("\n" + "="*60)
print("ANALYSIS: Top Performing Salespersons")
print("="*60)
salesperson_performance = df.groupby('Salesperson')['Total_Amount'].sum().sort_values(ascending=False)
print(salesperson_performance)

plt.figure(figsize=(10, 6))
salesperson_performance.plot(kind='bar', color='coral')
plt.title('Sales Performance by Salesperson', fontsize=16, fontweight='bold')
plt.xlabel('Salesperson', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/salesperson_performance.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/salesperson_performance.png")
plt.close()

# 6. Quantity Distribution
print("\n" + "="*60)
print("ANALYSIS: Quantity Distribution")
print("="*60)
print(df['Quantity'].describe())

plt.figure(figsize=(10, 6))
plt.hist(df['Quantity'], bins=20, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Distribution of Quantity Sold', fontsize=16, fontweight='bold')
plt.xlabel('Quantity', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/quantity_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/quantity_distribution.png")
plt.close()

# 7. Discount Analysis
print("\n" + "="*60)
print("ANALYSIS: Discount Impact on Sales")
print("="*60)
discount_analysis = df.groupby('Discount')['Total_Amount'].agg(['sum', 'mean', 'count'])
print(discount_analysis)

plt.figure(figsize=(12, 6))
discount_analysis['sum'].plot(kind='bar', color='orange')
plt.title('Total Sales by Discount Level', fontsize=16, fontweight='bold')
plt.xlabel('Discount Rate', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=0)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/discount_analysis.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/discount_analysis.png")
plt.close()

# 8. Heatmap: Product vs Region
print("\n" + "="*60)
print("ANALYSIS: Product Performance by Region (Heatmap)")
print("="*60)
product_region = df.groupby(['Product', 'Region'])['Total_Amount'].sum().unstack(fill_value=0)

plt.figure(figsize=(14, 8))
sns.heatmap(product_region, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Sales ($)'})
plt.title('Product Sales Heatmap by Region', fontsize=16, fontweight='bold')
plt.xlabel('Region', fontsize=12)
plt.ylabel('Product', fontsize=12)
plt.tight_layout()
plt.savefig('output/product_region_heatmap.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/product_region_heatmap.png")
plt.close()

# 9. Daily Sales Distribution
print("\n" + "="*60)
print("ANALYSIS: Daily Sales Pattern")
print("="*60)
df['Day_of_Week'] = df['Date'].dt.day_name()
daily_pattern = df.groupby('Day_of_Week')['Total_Amount'].sum()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_pattern = daily_pattern.reindex([d for d in day_order if d in daily_pattern.index])

plt.figure(figsize=(10, 6))
daily_pattern.plot(kind='bar', color='purple')
plt.title('Sales by Day of Week', fontsize=16, fontweight='bold')
plt.xlabel('Day of Week', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/daily_sales_pattern.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/daily_sales_pattern.png")
plt.close()

# 10. Product Profitability Analysis (NEW EXAMPLE)
print("\n" + "="*60)
print("ANALYSIS: Product Profitability Metrics")
print("="*60)

profitability = df.groupby('Product').agg({
    'Unit_Price': 'mean',
    'Quantity': 'mean',
    'Total_Amount': ['sum', 'count']
}).round(2)
profitability.columns = ['Avg_Price', 'Avg_Quantity', 'Total_Revenue', 'Transactions']
profitability['Revenue_per_Transaction'] = (
    profitability['Total_Revenue'] / profitability['Transactions']
).round(2)
profitability = profitability.sort_values('Revenue_per_Transaction', ascending=False)
print(profitability)

plt.figure(figsize=(12, 6))
profitability['Revenue_per_Transaction'].plot(kind='barh', color='green')
plt.title('Average Revenue per Transaction by Product', fontsize=16, fontweight='bold')
plt.xlabel('Revenue per Transaction ($)', fontsize=12)
plt.ylabel('Product', fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('output/product_profitability.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/product_profitability.png")
plt.close()

# 11. Summary Statistics
print("\n" + "="*60)
print("SUMMARY STATISTICS")
print("="*60)
total_revenue = df['Total_Amount'].sum()
total_transactions = len(df)
avg_transaction_value = df['Total_Amount'].mean()
top_product = product_sales.index[0]
top_region = region_sales.index[0]
top_salesperson = salesperson_performance.index[0]

summary = {
    'Total Revenue': f"${total_revenue:,.2f}",
    'Total Transactions': f"{total_transactions:,}",
    'Average Transaction Value': f"${avg_transaction_value:,.2f}",
    'Top Product': top_product,
    'Top Region': top_region,
    'Top Salesperson': top_salesperson,
    'Date Range': f"{df['Date'].min().date()} to {df['Date'].max().date()}"
}

print("\nKey Metrics:")
for key, value in summary.items():
    print(f"  {key}: {value}")

# Save summary to text file
with open('output/analysis_summary.txt', 'w') as f:
    f.write("SALES DATA ANALYSIS SUMMARY\n")
    f.write("="*60 + "\n\n")
    for key, value in summary.items():
        f.write(f"{key}: {value}\n")
    f.write("\n\nTop 10 Products by Sales:\n")
    for i, (product, sales) in enumerate(product_sales.head(10).items(), 1):
        f.write(f"{i}. {product}: ${sales:,.2f}\n")

print("\n[OK] Saved: output/analysis_summary.txt")
print("\n" + "="*60)
print("ANALYSIS COMPLETE!")
print("="*60)
print(f"\nAll visualizations saved in the 'output' directory.")
print(f"Total files generated: {len([f for f in os.listdir('output') if f.endswith('.png')])} visualizations")

