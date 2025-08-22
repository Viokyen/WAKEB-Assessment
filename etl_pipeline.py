import pandas as pd

def load_data():
    try:
        # Fixed the filename - it was missing an 's'
        df = pd.read_csv('sales_transactions.csv')
        return df
    # Added basic error handling in case file doesn't exist
    except FileNotFoundError:
        print("Error: Could not find 'sales_transactions.csv' file. Make sure it's in the same folder.")
        return None

def clean_data(df):
    df = df.copy()
    
    # Remove duplicates - need to use inplace=True to actually remove them
    df.drop_duplicates(inplace=True)

    # Convert date column - was using wrong column name before
    df['transaction_date'] = pd.to_datetime(df['transaction_date'], format='mixed')

    # Remove rows with missing prices since we can't calculate revenue without them
    df = df.dropna(subset=['unit_price'])

    # Fix inconsistent product names (some have different capitalization)
    df['product_name'] = df['product_name'].str.strip().str.title()
    
    # Fix the quantity filter - should keep positive quantities, not negative ones
    df = df[df['quantity'] >= 0]

    # Fix revenue calculation - should multiply price by quantity, not add them
    df['total_revenue'] = df['unit_price'] * df['quantity']

    return df

def aggregate_data(df):
    # Group by product name instead of ID so results are more readable
    summary = df.groupby('product_name')['total_revenue'].sum()
    return summary

def main():
    # Load the data
    df = load_data()
    
    # Check if file was loaded successfully
    if df is None:
        return
    
    # Clean it up
    df_clean = clean_data(df)
    
    # Get summary by product
    summary = aggregate_data(df_clean)
    
    print("Revenue summary per product:")
    print(summary)
    print(f"\nTotal revenue: ${summary.sum():.2f}")

if __name__ == "__main__":
    main()
