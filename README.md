# Sales Data Analysis Project

[![CI](https://github.com/Sahil-SDE/Web/actions/workflows/ci.yml/badge.svg)](https://github.com/Sahil-SDE/Web/actions/workflows/ci.yml)

## Overview

This project performs comprehensive exploratory data analysis (EDA) on sales data to uncover insights about sales performance, trends, and patterns. The analysis includes visualizations, statistical summaries, and key performance indicators.

## Project Structure

```text
DATA ANALYST/
│
├── generate_dataset.py      # Script to generate sample sales dataset
├── data_analysis.py         # Main analysis script
├── sales_data.csv           # Generated sales dataset
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── output/                 # Generated visualizations and reports
   ├── monthly_sales_trend.png
   ├── sales_by_product.png
   ├── sales_by_category_pie.png
   ├── sales_by_region.png
   ├── salesperson_performance.png
   ├── quantity_distribution.png
   ├── discount_analysis.png
   ├── product_region_heatmap.png
   ├── daily_sales_pattern.png
   └── analysis_summary.txt
```

## Features

### Data Analysis Components

1. **Time Series Analysis**
   - Monthly sales trends throughout 2023
   - Daily sales patterns by day of week

2. **Product Analysis**
   - Sales performance by product
   - Product sales distribution by region (heatmap)
   - Top performing products

3. **Geographic Analysis**
   - Sales by region
   - Regional performance comparison

4. **Performance Analysis**
   - Salesperson performance rankings
   - Individual contribution metrics

5. **Business Insights**
   - Category-wise sales distribution
   - Discount impact on sales
   - Quantity distribution patterns

## Dataset Description

The sales dataset contains the following fields:

- **Date**: Transaction date
- **Product**: Product name (Laptop, Mouse, Keyboard, etc.)
- **Category**: Product category (Electronics, Accessories, Devices)
- **Region**: Sales region (North, South, East, West, Central)
- **Salesperson**: Name of the salesperson
- **Quantity**: Number of units sold
- **Unit_Price**: Price per unit
- **Discount**: Discount percentage applied
- **Total_Amount**: Final sale amount after discount

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation Steps

1. **Clone or navigate to the project directory**

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Step 1: Generate Dataset

Generate the sample sales dataset:

```bash
python generate_dataset.py
```

This will create `sales_data.csv` with 5,000 sales transactions.

### Step 2: Run Analysis

Execute the main analysis script:

```bash
python data_analysis.py
```

This will:
- Load and examine the dataset
- Perform data quality checks
- Generate 9 visualization charts
- Create a summary report
- Save all outputs in the `output/` directory

## Output Files

All analysis outputs are saved in the `output/` directory:

### Visualizations

1. **monthly_sales_trend.png** - Line chart showing sales trends over months
2. **sales_by_product.png** - Bar chart of total sales by product
3. **sales_by_category_pie.png** - Pie chart of category distribution
4. **sales_by_region.png** - Horizontal bar chart of regional sales
5. **salesperson_performance.png** - Bar chart ranking salespersons
6. **quantity_distribution.png** - Histogram of quantity sold
7. **discount_analysis.png** - Bar chart showing discount impact
8. **product_region_heatmap.png** - Heatmap of product sales by region
9. **daily_sales_pattern.png** - Bar chart of sales by day of week

### Reports

- **analysis_summary.txt** - Text summary with key metrics and insights

## Key Metrics Calculated

- Total Revenue
- Total Number of Transactions
- Average Transaction Value
- Top Performing Products
- Top Performing Regions
- Top Performing Salespersons
- Sales Trends and Patterns

## Technologies Used

- **Python 3.x** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Matplotlib** - Data visualization
- **Seaborn** - Advanced statistical visualizations

## Analysis Insights

The analysis provides insights into:

1. **Seasonal Trends**: Identifies peak sales periods and seasonal patterns
2. **Product Performance**: Highlights best-selling products and categories
3. **Geographic Distribution**: Shows regional sales patterns
4. **Team Performance**: Evaluates individual salesperson contributions
5. **Discount Effectiveness**: Analyzes the impact of discounts on sales
6. **Customer Behavior**: Reveals purchasing patterns and preferences

## Customization

You can customize the analysis by:

- Modifying `generate_dataset.py` to create datasets with different characteristics
- Adding new analysis sections in `data_analysis.py`
- Adjusting visualization styles and colors
- Changing date ranges or adding filters

## Future Enhancements

Potential improvements:

- Predictive analytics using machine learning
- Customer segmentation analysis
- Inventory analysis and recommendations
- Interactive dashboards (using Plotly/Dash)
- Automated report generation (PDF/HTML)
- Database integration for real-time data

## License

This project is open source and available for educational and commercial use.

## Author

Data Analysis Project - Created for comprehensive sales data exploration and insights.

---

**Note**: This is a sample project using synthetic data. For production use, replace the dataset generation script with actual data loading from your database or CSV files.

## Run locally (recommended)

Follow these steps to set up a development environment and run the full pipeline locally (Windows PowerShell examples):

1. Create and activate a venv (if you haven't already):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

1. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

1. Generate the dataset and run analysis (two commands):

```powershell
python "generate_dataset (1).py"
python "data_analysis (1).py"
```

Outputs will be saved into the `output/` directory.

## Docker (optional)

Build and run the project in Docker (Linux container):

```powershell
# Create output dir on host if it doesn't exist (PowerShell)
if (-not (Test-Path -Path "output")) { New-Item -ItemType Directory -Path "output" }

# Build the image
docker build -t sales-analysis:latest .

# Run the image and mount the host output directory so generated files persist on the host
docker run --rm -v "C:\\Users\\shahi\\Downloads\\New folder (3)\\output:/app/output" sales-analysis:latest
```

Notes:

- The Docker image runs the dataset generation and analysis by default.
- Mounting `output` ensures generated PNGs and the summary file are persisted on the host.

