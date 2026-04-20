import pandas as pd

def clean_data(df):
    # Fill missing values forward
    df.fillna(method='ffill', inplace=True)
    
    # Remove duplicate rows
    df.drop_duplicates(inplace=True)
    
    return df