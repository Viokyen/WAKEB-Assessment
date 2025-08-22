# Sales ETL Pipeline - Fixed Version

## What This Does
This script processes sales transaction data to calculate total revenue by product. I fixed several bugs in the original code to make it work correctly.

## Files
- `etl_pipeline.py` - The main script (with bugs fixed)
- `sales_transactions.csv` - The data file
- `explanation.md` - Details about what I fixed
- `README.md` - This file

## How to Run It

1. Make sure you have pandas installed:
```bash
pip install pandas
```

2. Put both the Python file and CSV file in the same folder

3. Run the script:
```bash
python etl_pipeline.py
```

## What You'll See

The script will print out revenue totals for each product, something like:
```
Revenue summary per product:
product_name
Apple iPhone X        3999.96
Google Pixel 6        1199.00
Samsung Galaxy S20    2550.00

Total revenue: $7748.96
```

## Main Bugs I Fixed

1. **Wrong filename** - Script was looking for the wrong CSV file
2. **Duplicates not removed** - Function was called but didn't actually do anything
3. **Wrong column name** - Tried to convert 'date' column that doesn't exist
4. **Backwards filter** - Was keeping negative quantities instead of removing them
5. **Wrong math** - Was adding price + quantity instead of multiplying
6. **Confusing results** - Grouped by ID codes instead of readable product names

## Notes

- The script removes rows with missing prices since we can't calculate revenue without them
- Negative quantities are filtered out (probably data errors)
- Results are grouped by product name for easier reading

See `explanation.md` for more details about each fix.
