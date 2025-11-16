import os
import sys

EXPECTED_FILES = [
    'monthly_sales_trend.png',
    'sales_by_product.png',
    'sales_by_category_pie.png',
    'sales_by_region.png',
    'salesperson_performance.png',
    'quantity_distribution.png',
    'discount_analysis.png',
    'product_region_heatmap.png',
    'daily_sales_pattern.png',
    'product_profitability.png',
    'analysis_summary.txt'
]


def verify_output(output_dir='output'):
    missing = []
    for name in EXPECTED_FILES:
        path = os.path.join(output_dir, name)
        if not os.path.exists(path):
            missing.append(name)

    if missing:
        raise FileNotFoundError(f"Missing expected output files: {missing}")
    return True


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'output'
    try:
        ok = verify_output(out)
        print(f"All expected output files exist in '{out}'.")
        sys.exit(0)
    except Exception as e:
        print('VERIFY FAILED:', e)
        sys.exit(2)
