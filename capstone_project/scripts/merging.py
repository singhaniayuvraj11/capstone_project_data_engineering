import pandas as pd

def merge_data(customers, orders, products):
    # Merge orders with customers
    df = pd.merge(orders, customers, on='customer_id', how='inner')
    
    # Merge with products
    df = pd.merge(df, products, on='product_id', how='inner')
    
    return df