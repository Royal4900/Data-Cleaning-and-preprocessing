# Enhancement Guide: Adding New Analyses

This guide shows you how to extend the Sales Data Analysis project with custom analyses. All examples follow the project's established patterns.

---

## Example 1: Product Profitability Analysis

### What It Does
Calculates profit margins by analyzing discounts vs. quantities sold.

### Code Template
```python
# Add this to data_analysis (1).py after the "Discount Analysis" section

print("\n" + "="*60)
print("ANALYSIS: Product Profitability (Price-to-Quantity Ratio)")
print("="*60)

# Calculate average unit price and quantity by product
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

# Visualize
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
```

---

## Example 2: Seasonal Trend Analysis (Enhanced)

### What It Does
Shows how Q4 (Nov-Dec) sales differ from other quarters, validating the seasonality built into the data.

### Code Template
```python
print("\n" + "="*60)
print("ANALYSIS: Quarterly Sales Performance & Seasonality")
print("="*60)

# Add quarter column
df['Quarter'] = df['Date'].dt.quarter
quarterly_sales = df.groupby('Quarter')['Total_Amount'].agg(['sum', 'mean', 'count'])
quarterly_sales.index = ['Q1', 'Q2', 'Q3', 'Q4']
print(quarterly_sales)

# Calculate Q4 uplift (should be ~20-50% higher)
q4_average = quarterly_sales.loc['Q4', 'mean']
other_avg = quarterly_sales.loc[['Q1', 'Q2', 'Q3'], 'mean'].mean()
uplift_percent = ((q4_average - other_avg) / other_avg * 100)
print(f"\nQ4 Uplift vs Other Quarters: {uplift_percent:.1f}%")

# Visualize
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Bar chart for total sales
quarterly_sales['sum'].plot(kind='bar', ax=ax1, color=['lightblue', 'lightblue', 'lightblue', 'orange'])
ax1.set_title('Total Sales by Quarter', fontsize=14, fontweight='bold')
ax1.set_ylabel('Total Sales ($)', fontsize=11)
ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)
ax1.grid(True, alpha=0.3, axis='y')

# Average per transaction
quarterly_sales['mean'].plot(kind='bar', ax=ax2, color=['lightblue', 'lightblue', 'lightblue', 'orange'])
ax2.set_title('Average Transaction Value by Quarter', fontsize=14, fontweight='bold')
ax2.set_ylabel('Avg Transaction ($)', fontsize=11)
ax2.set_xticklabels(ax2.get_xticklabels(), rotation=0)
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('output/quarterly_seasonality.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/quarterly_seasonality.png")
plt.close()
```

---

## Example 3: Salesperson-Category Performance Matrix

### What It Does
Creates a 2D analysis showing which salespersons perform best in which categories.

### Code Template
```python
print("\n" + "="*60)
print("ANALYSIS: Salesperson Performance by Category")
print("="*60)

# Create crosstab
salesperson_category = df.groupby(['Salesperson', 'Category'])['Total_Amount'].sum().unstack(fill_value=0)
print(salesperson_category)

# Visualize as stacked bar chart
fig, ax = plt.subplots(figsize=(12, 6))
salesperson_category.plot(kind='bar', stacked=True, ax=ax, 
                          color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
plt.title('Sales by Salesperson and Category', fontsize=16, fontweight='bold')
plt.xlabel('Salesperson', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/salesperson_category_performance.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/salesperson_category_performance.png")
plt.close()
```

---

## Example 4: Top 5 Transactions Analysis

### What It Does
Identifies and displays the highest-value individual transactions.

### Code Template
```python
print("\n" + "="*60)
print("ANALYSIS: Top 5 Highest Value Transactions")
print("="*60)

# Get top 5 transactions
top_5 = df.nlargest(5, 'Total_Amount')[['Date', 'Product', 'Region', 'Salesperson', 
                                          'Quantity', 'Unit_Price', 'Total_Amount']]
print(top_5.to_string())

# Create summary
print("\nTop 5 Transaction Details:")
for idx, (i, row) in enumerate(top_5.iterrows(), 1):
    print(f"{idx}. {row['Date'].date()} | {row['Product']} | {row['Region']} | " +
          f"Qty: {row['Quantity']} | ${row['Total_Amount']:,.2f}")
```

---

## Example 5: Monthly Growth Rate Analysis

### What It Does
Calculates month-over-month growth to identify trends.

### Code Template
```python
print("\n" + "="*60)
print("ANALYSIS: Month-over-Month Sales Growth Rate")
print("="*60)

# Calculate monthly totals
df['Year_Month'] = df['Date'].dt.to_period('M')
monthly_totals = df.groupby('Year_Month')['Total_Amount'].sum()

# Calculate growth rate
growth_rate = monthly_totals.pct_change() * 100  # Convert to percentage
print(f"Monthly Growth Rates (%):")
for month, rate in growth_rate.items():
    status = "📈 Up" if rate > 0 else "📉 Down"
    print(f"  {month}: {rate:+.2f}% {status}")

# Visualize
plt.figure(figsize=(12, 6))
growth_rate.dropna().plot(kind='bar', color=['green' if x > 0 else 'red' for x in growth_rate.dropna()])
plt.title('Month-over-Month Sales Growth Rate', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Growth Rate (%)', fontsize=12)
plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('output/monthly_growth_rate.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: output/monthly_growth_rate.png")
plt.close()
```

---

## How to Use These Examples

### Step 1: Choose an Example
Pick one of the examples above that interests you.

### Step 2: Add to Your Script
1. Open `data_analysis (1).py`
2. Find the end of the existing analyses (around line 220, before "# 10. Summary Statistics")
3. Paste the code template
4. Save the file

### Step 3: Run the Enhanced Analysis
```bash
.\.venv\Scripts\python.exe 'data_analysis (1).py'
```

### Step 4: Update the Summary Report
If you want your new visualization included in `analysis_summary.txt`, add it to the summary section:

```python
# In the "# Save summary to text file" section, add:
f.write("\nNew Analysis: [Your Title]\n")
f.write("Check output/[your_filename].png for visualization.\n")
```

---

## Modification Tips

### Change Visualization Style
```python
# Use different color schemes
plt.style.use('seaborn-v0_8-darkgrid')  # Dark background
colors = sns.color_palette("coolwarm", len(data))  # Different palette

# Adjust figure size
plt.figure(figsize=(16, 8))  # Wider/taller
```

### Add Error Bars (for uncertainty)
```python
grouped = df.groupby('Product')['Total_Amount'].agg(['mean', 'std'])
plt.errorbar(grouped.index, grouped['mean'], yerr=grouped['std'], 
            fmt='o', capsize=5, capthick=2)
```

### Create Subplots
```python
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
data1.plot(ax=ax1, title='Left Plot')
data2.plot(ax=ax2, title='Right Plot')
plt.tight_layout()
```

### Filter Data Before Analysis
```python
# Only Q4 data
q4_data = df[df['Date'].dt.month.isin([11, 12])]

# Specific region
north_data = df[df['Region'] == 'North']

# Multiple conditions
electronics = df[(df['Category'] == 'Electronics') & (df['Discount'] == 0)]
```

---

## Common Patterns Reference

| Task | Code Snippet |
|------|---------|
| Group by one dimension | `df.groupby('Product')['Total_Amount'].sum()` |
| Group by multiple dimensions | `df.groupby(['Product', 'Region'])['Total_Amount'].sum()` |
| Get top N items | `df.nlargest(10, 'Total_Amount')` |
| Calculate percentage | `(value / total * 100)` or `.pct_change() * 100` |
| Filter by date | `df[df['Date'] > '2023-06-01']` |
| Add helper column | `df['Quarter'] = df['Date'].dt.quarter` |
| Round values | `.round(2)` for 2 decimal places |
| Sort results | `.sort_values('column_name', ascending=False)` |

---

## Testing Your New Analysis

Before running the full script, test your code snippet:

```python
# Test in Python REPL
import pandas as pd
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Paste your code here to test
# It will show errors immediately
```

---

## Need Help?

Refer to `.github/copilot-instructions.md` for:
- Data field definitions
- Visualization templates
- Debugging tips
- Best practices

**Happy analyzing!** 🎉
