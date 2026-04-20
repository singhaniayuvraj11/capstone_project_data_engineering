import pandas as pd
import logging
from cleaning import clean_data
from merging import merge_data

# Setup logging
logging.basicConfig(
    filename='../logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():
    try:
        logging.info("Pipeline started")

        # Load datasets
        customers = pd.read_csv('../data/customers.csv')
        orders = pd.read_csv('../data/orders.csv')
        products = pd.read_csv('../data/products.csv')

        logging.info("Data loaded successfully")

        # Clean datasets
        customers = clean_data(customers)
        orders = clean_data(orders)

        logging.info("Data cleaned")

        # Merge datasets
        final_df = merge_data(customers, orders, products)

        logging.info("Data merged")

        # Save output
        final_df.to_csv('../output/final_output.csv', index=False)

        logging.info("Output saved successfully")

        print("Pipeline executed successfully!")

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print("Error occurred. Check logs.")

if __name__ == "__main__":
    run_pipeline()