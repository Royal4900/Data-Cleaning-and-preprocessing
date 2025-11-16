# Quick Reference: Common Analysis Patterns

## Copy-Paste Code Snippets for Quick Additions

### 1. Calculate Metrics by Dimension
```python
# Single metric
result = df.groupby('Product')['Total_Amount'].sum().sort_values(ascending=False)

# Multiple metrics
result = df.groupby('Product')['Total_Amount'].agg(['sum', 'mean', 'count', 'std'])

# Multiple groupings
result = df.groupby(['Region', 'Category'])['Total_Amount'].sum().unstack()
```

### 2. Filter Data
```python
# Single condition
filtered = df[df['Region'] == 'North']

# Multiple conditions (AND)
filtered = df[(df['Category'] == 'Electronics') & (df['Discount'] == 0)]

# Multiple conditions (OR)
filtered = df[(df['Region'] == 'North') | (df['Region'] == 'South')]

# Date range
filtered = df[(df['Date'] >= '2023-11-01') & (df['Date'] <= '2023-12-31')]
```

### 3. Create New Columns
```python
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter
df['Day_of_Week'] = df['Date'].dt.day_name()
df['Profit_Margin'] = ((df['Unit_Price'] * df['Quantity']) - df['Total_Amount']) / (df['Unit_Price'] * df['Quantity']) * 100
```

### 4. Top/Bottom Items
```python
# Top 5
top_5 = df.nlargest(5, 'Total_Amount')

# Bottom 5
bottom_5 = df.nsmallest(5, 'Total_Amount')

# Top items per group
top_per_region = df.groupby('Region').apply(lambda x: x.nlargest(3, 'Total_Amount'))
```

### 5. Bar Chart (Horizontal)
```python
plt.figure(figsize=(12, 6))
data.sort_values().plot(kind='barh', color='steelblue')
plt.title('Title', fontsize=16, fontweight='bold')
plt.xlabel('Value', fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('output/name.png', dpi=300, bbox_inches='tight')
plt.close()
```

### 6. Pie Chart
```python
plt.figure(figsize=(10, 6))
colors = sns.color_palette("husl", len(data))
plt.pie(data.values, labels=data.index, autopct='%1.1f%%', colors=colors)
plt.title('Title', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('output/name.png', dpi=300, bbox_inches='tight')
plt.close()
```

### 7. Heatmap
```python
plt.figure(figsize=(12, 8))
pivot = df.groupby(['Dim1', 'Dim2'])['Value'].sum().unstack(fill_value=0)
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Sales ($)'})
plt.title('Title', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('output/name.png', dpi=300, bbox_inches='tight')
plt.close()
```

### 8. Line Chart (Time Series)
```python
plt.figure(figsize=(14, 6))
plt.plot(dates, values, marker='o', linewidth=2, markersize=8, color='steelblue')
plt.title('Title', fontsize=16, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Value', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('output/name.png', dpi=300, bbox_inches='tight')
plt.close()
```

### 9. Stacked Bar Chart
```python
plt.figure(figsize=(12, 6))
pivot = df.groupby(['Category', 'Region'])['Total_Amount'].sum().unstack()
pivot.plot(kind='bar', stacked=True)
plt.title('Title', fontsize=16, fontweight='bold')
plt.legend(title='Region', bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig('output/name.png', dpi=300, bbox_inches='tight')
plt.close()
```

### 10. Percentage Change
```python
# Calculate % increase
pct_increase = ((new_value - old_value) / old_value * 100)

# Month-over-month growth
df_sorted = df.sort_values('Date')
df_sorted['MoM_Growth_%'] = df_sorted.groupby('Product')['Total_Amount'].pct_change() * 100
```

---

## Common Mistakes & Fixes

| Mistake | Fix |
|---------|-----|
| `AttributeError: 'Series' has no attribute 'apply'` on a non-grouped Series | Use `.map()` instead of `.apply()` |
| `KeyError: 'column_name'` | Check column name spelling (case-sensitive) |
| Plot appears blank | Add `plt.show()` at end OR ensure you have data |
| `ValueError: x and y must have same length` | Ensure aligned indices when plotting |
| Date column sorting wrong | Use `pd.to_datetime()` before sorting |
| Missing values in output | Use `.fillna(0)` or `.dropna()` |

---

## Workflow Checklist

When adding a new analysis:

- [ ] Write analysis code and test separately first
- [ ] Add print header: `print("\n" + "="*60)`
- [ ] Print results: `print(result)`
- [ ] Create figure: `plt.figure(figsize=(12, 6))`
- [ ] Add visualization
- [ ] Save with: `plt.savefig('output/name.png', dpi=300, bbox_inches='tight')`
- [ ] Close figure: `plt.close()`
- [ ] Run full script to verify no errors

---

## Performance Tips

- **Large datasets**: Use `.sample(n=1000)` for testing, run full later
- **Multiple groupbys**: Chain operations instead of looping
- **Memory**: Use `.astype('category')` for columns with few unique values
- **Plotting speed**: Reduce number of data points for very large datasets

---

## Where to Find Things

| Item | Location |
|------|----------|
| Data | `sales_data.csv` |
| Main analysis | `data_analysis (1).py` |
| Data generation | `generate_dataset (1).py` |
| Visualizations | `output/` folder |
| Guidelines | `.github/copilot-instructions.md` |
| Enhancement examples | `ENHANCEMENT_GUIDE.md` |
| This reference | `QUICK_REFERENCE.md` |

---

## Example: Add New Analysis in 3 Steps

**Goal**: Add average price per region

```python
# Step 1: Calculate
avg_price = df.groupby('Region')['Unit_Price'].mean().sort_values(ascending=False)
print(avg_price)

# Step 2: Visualize
plt.figure(figsize=(10, 6))
avg_price.plot(kind='bar', color='teal')
plt.title('Average Unit Price by Region', fontsize=16, fontweight='bold')
plt.ylabel('Avg Price ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')

# Step 3: Save
plt.tight_layout()
plt.savefig('output/avg_price_by_region.png', dpi=300, bbox_inches='tight')
plt.close()
```

That's it! ✅
