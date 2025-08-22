# ETL Pipeline Bug Fixes

## Problems I Found and How I Fixed Them

### 1. Wrong filename
**Problem**: The script was looking for `sales_transaction.csv` but the actual file is `sales_transactions.csv` (with an 's').
**Fix**: Changed the filename in the load_data function.

### 2. Duplicates weren't actually being removed
**Problem**: `df.drop_duplicates()` was called but the result wasn't saved back to the dataframe.
**Fix**: Added `inplace=True` so the duplicates actually get removed: `df.drop_duplicates(inplace=True)`

### 3. Wrong column name for dates
**Problem**: The code tried to convert a column called 'date' but the actual column is called 'transaction_date'.
**Fix**: Used the correct column name: `df['transaction_date'] = pd.to_datetime(df['transaction_date'])`

### 4. Backwards quantity filter
**Problem**: The filter `df[df['quantity'] < 0]` was keeping rows with negative quantities, which doesn't make sense for sales.
**Fix**: Changed it to `df[df['quantity'] >= 0]` to keep positive quantities and remove negative ones.

### 5. Wrong math for revenue
**Problem**: Revenue was calculated as `unit_price + quantity` which is just adding price and quantity together.
**Fix**: Changed it to `unit_price * quantity` which is the correct way to calculate total revenue.

### 6. Confusing grouping
**Problem**: Results were grouped by product_id which shows codes like "iPhoneX" instead of readable names.
**Fix**: Changed to group by 'product_name' so results show "Apple iPhone X" instead of "iPhoneX".

### 7. Inconsistent product names
**Problem**: Same products had different formatting ("Apple iPhone X" vs "apple iphone x ") so they were counted as separate products.
**Fix**: Added `df['product_name'] = df['product_name'].str.strip().str.title()` to standardize the formatting.

## Data Issues I Found

When I looked at the CSV file, I found some problems:
- Some rows have missing prices (unit_price is empty)
- One transaction has a negative quantity (-1)
- Product names have inconsistent formatting ("Apple iPhone X" vs "apple iphone x ")
- Date formats are mixed (some use 2023-06-01, others use 06/02/2023)

## How I Handled These Issues

- **Missing prices**: Removed these rows since we can't calculate revenue without a price
- **Negative quantities**: Filtered these out since they're probably data errors
- **Date formats**: pandas.to_datetime() handles different formats automatically
- **Product name formatting**: Fixed this by standardizing all names with `.str.strip().str.title()` so "apple iphone x " becomes "Apple Iphone X"

## Results

After fixing the bugs, the script now:
- Actually loads the correct file
- Removes duplicate transactions properly
- Calculates revenue correctly (price × quantity)
- Shows results by product name instead of cryptic IDs
- Handles missing data appropriately

The final output shows revenue totals for each product, which makes sense for business reporting.
